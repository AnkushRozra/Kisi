import inspect
import io
import json
import re
import unittest
import warnings
from pathlib import Path
from unittest import mock
from urllib.parse import parse_qsl, urlsplit

import requests
from requests.adapters import HTTPAdapter

import kisi
from kisi.base import BaseAction

HERE = Path(__file__).parent
# What Kisi's official API reference says about each endpoint this package uses
API = json.loads((HERE / "kisi_api.json").read_text(encoding="utf8"))


def reply(status=200, body=None, headers=None):
    response = requests.Response()
    response.status_code = status
    response.reason = {401: "Unauthorized", 404: "Not Found", 503: "Service Unavailable"}.get(status, "OK")
    response.headers.update(headers or {})
    response._content = body if isinstance(body, bytes) else b"" if body is None else json.dumps(body).encode()
    return response


class Server:
    """Stands in for the network and keeps the requests that were really prepared."""

    def __init__(self, *replies):
        self.replies = list(replies)
        self.requests = []
        self.options = []

    def send(self, adapter, request, **options):
        self.requests.append(request)
        self.options.append(options)
        answer = self.replies.pop(0) if len(self.replies) > 1 else self.replies[0]
        if isinstance(answer, Exception):
            raise answer
        answer.request, answer.url, answer.raw = request, request.url, io.BytesIO()
        return answer

    def __enter__(self):
        self.patch = mock.patch.object(HTTPAdapter, "send", lambda *a, **k: self.send(*a, **k))
        self.patch.start()
        return self

    def __exit__(self, *_):
        self.patch.stop()


def connect(**options):
    with Server(reply(body=[])):
        return kisi.Connect("secret-key", **options)


def find(ks, name):
    part, function = name.split(".")
    return getattr(getattr(ks, part), function)


def public_functions(ks):
    return {
        f"{part}.{name}"
        for part, action in vars(ks).items()
        if isinstance(action, BaseAction)
        for name, _ in inspect.getmembers(action, inspect.ismethod)
        if not name.startswith("_")
    }


class ConnectTest(unittest.TestCase):
    def test_login(self):
        with Server(reply(body=[])) as server:
            kisi.Connect("secret-key", timeout=4)
        request = server.requests[0]
        self.assertEqual((request.method, request.url), ("GET", "https://api.kisi.io/organizations"))
        self.assertEqual(request.headers["Authorization"], "KISI-LOGIN secret-key")
        self.assertEqual(server.options[0]["timeout"], 4)
        self.assertIs(server.options[0]["verify"], True)

    def test_rejected(self):
        error = {"error": "Access denied.", "code": "afc496"}
        with Server(reply(401, error)), self.assertRaisesRegex(Exception, "Authentication failed") as caught:
            kisi.Connect("secret-key")
        self.assertIsInstance(caught.exception, kisi.AuthenticationError)
        self.assertEqual((caught.exception.status_code, caught.exception.code), (401, "afc496"))
        self.assertNotIn("secret-key", str(caught.exception))

    def test_no_connection(self):
        with Server(requests.ConnectTimeout("slow")), self.assertRaises(kisi.KisiError) as caught:
            kisi.Connect("secret-key")
        self.assertIsNone(caught.exception.status_code)


class EndpointTest(unittest.TestCase):
    """Calls every function and compares the request with the API reference."""

    def call(self, name):
        function = find(connect(), name)
        args, kwargs = [], {}
        rules = API[name]
        for parameter in inspect.signature(function).parameters.values():
            if parameter.kind is parameter.VAR_KEYWORD:
                known = set(inspect.signature(function).parameters)
                extra = rules["query"] if rules["endpoint"].startswith("GET") else rules["fields"]
                kwargs.update({key: f"v-{key}" for key in extra if key not in known})
            elif parameter.default is parameter.empty:
                args.append(f"v-{parameter.name}")
            else:
                kwargs[parameter.name] = f"v-{parameter.name}"
        with Server(reply(body={"id": 1})) as server, warnings.catch_warnings():
            warnings.simplefilter("ignore", DeprecationWarning)
            self.assertEqual(function(*args, **kwargs), {"id": 1})
        return server.requests[0]

    # Sent by earlier versions, and no longer in the reference
    NOT_IN_REFERENCE = {"user.fetch_users": {"confirmed"}, "camera.fetch_cameras": {"floor_id"}}

    def test_every_function(self):
        for name, rules in API.items():
            with self.subTest(name):
                request = self.call(name)
                url = urlsplit(request.url)
                method, path = rules["endpoint"].split(" ")
                self.assertEqual(request.method, method)
                self.assertRegex(url.path, "^" + re.sub(r"{\w+}", r"v-\\w+", path) + "$")
                query = dict(parse_qsl(url.query))
                old = self.NOT_IN_REFERENCE.get(name, set())
                self.assertEqual(set(query) - old - set(rules["query"]), set())
                self.assertTrue(all(value == f"v-{key}" for key, value in query.items()))
                self.assertEqual(request.headers["Authorization"], "KISI-LOGIN secret-key")
                if rules["body"] is None:
                    self.assertIsNone(request.body)
                    continue
                body = json.loads(request.body)
                self.assertEqual(set(body) - set(rules["body"]), set())
                fields = body[rules["body"][-1] if name == "lock.unlock_lock" else self.root(rules)]
                self.assertEqual(set(fields) - set(rules["fields"]) - {"proximity_proof"}, set())
                if name != "lock.unlock_lock":
                    self.assertEqual(set(rules["required"]) - set(fields), set())
                self.assertTrue(all(value == f"v-{key}" for key, value in fields.items()))

    @staticmethod
    def root(rules):
        return next(key for key in rules["body"] if key not in ("token", "context"))

    def test_every_function_is_checked(self):
        self.assertEqual(public_functions(connect()) - set(API), {"camera.fetch_video_link"})


class OriginalFunctionsTest(unittest.TestCase):
    """Exact requests for the functions that 1.4 had."""

    def check(self, name, args, kwargs, method, path, query=None, body=None, **options):
        ks = connect(**options)
        with Server(reply(body={"id": 1})) as server:
            result = find(ks, name)(*args, **kwargs)
        request = server.requests[0]
        url = urlsplit(request.url)
        self.assertEqual(
            (request.method, url.path, dict(parse_qsl(url.query)), request.body and json.loads(request.body)),
            (method, path, query or {}, body),
        )
        self.assertEqual(result, {"id": 1})

    def test_users(self):
        self.check("user.fetch_users", (), {"confirmed": True}, "GET", "/users",
                   {"confirmed": "true", "limit": "50", "offset": "0"})
        self.check("user.create_user", ("Ann", "a@b.c"), {}, "POST", "/users",
                   body={"user": {"name": "Ann", "email": "a@b.c"}})
        self.check("user.update_user", (5,), {"access_enabled": False}, "PATCH", "/users/5",
                   body={"user": {"access_enabled": False}})
        self.check("user.fetch_current_user", (), {}, "GET", "/user")
        self.check("user.update_current_user", ("Ann",), {}, "PATCH", "/user", body={"user": {"name": "Ann"}})
        self.check("user.delete_current_user", (), {}, "DELETE", "/user")

    def test_register_user(self):
        self.check("user.register_user", ("Ann", "a@b.c", "pw", True), {"token": "jwt"}, "POST", "/users/sign_up",
                   body={"user": {"name": "Ann", "password": "pw", "terms_and_conditions": True}, "token": "jwt"})
        self.check("user.register_user", ("Ann", "a@b.c", "pw", True), {}, "POST", "/users/sign_up",
                   body={"user": {"name": "Ann", "email": "a@b.c", "password": "pw", "terms_and_conditions": True}})

    def test_groups(self):
        self.check("group.fetch_groups", (), {}, "GET", "/groups", {"limit": "10", "offset": "0"})
        self.check("group.update_group", (5, "Name"), {}, "PATCH", "/groups/5", body={"group": {"name": "Name"}})

    def test_cards(self):
        self.check("card.create_card", ("tok", "mifare"), {}, "POST", "/cards",
                   body={"card": {"token": "tok", "type": "mifare"}})
        self.check("card.create_card", (), {"card_type": "x", "uid": "u"}, "POST", "/cards",
                   body={"card": {"type": "x", "uid": "u"}})
        with self.assertWarns(DeprecationWarning):
            self.check("card.update_card", (5, "1234"), {}, "PATCH", "/cards/5",
                       body={"card": {"two_factor_pin": "1234"}})

    def test_cameras(self):
        self.check("camera.create_camera", (4, "r"), {"place_id": 2}, "POST", "/cameras",
                   body={"camera": {"lock_id": 4, "remote_id": "r", "place_id": 2, "enabled": True,
                                    "supports_clips": True, "supports_images": True, "supports_thumbnails": True}})
        self.check("camera.update_camera", (5,), {"name": "N"}, "PATCH", "/cameras/5", body={"camera": {"name": "N"}})
        self.check("camera.fetch_video_link", (5, 99), {}, "GET", "/cameras/5/video_link", {"timestamp": "99"})

    def test_locks(self):
        self.check("lock.unlock_lock", (5, 1.5, 2.5), {}, "POST", "/locks/5/unlock",
                   body={"context": {"location": {"latitude": 1.5, "longitude": 2.5}}, "lock": {"proximity_proof": None}})
        self.check("lock.unlock_lock", (5,), {}, "POST", "/locks/5/unlock", body={"lock": {"proximity_proof": None}})
        self.check("lock.create_lock", ("Door", 3), {"floor_id": 1}, "POST", "/locks",
                   body={"lock": {"name": "Door", "place_id": 3, "floor_id": 1}})


class AnswerTest(unittest.TestCase):
    def test_empty_success_is_true(self):
        ks = connect()
        with Server(reply(204)), mock.patch("kisi.base.logger.error") as log:
            self.assertIs(ks.lock.lock_down_lock(1), True)
        log.assert_not_called()

    def test_failure_is_logged_and_none(self):
        ks = connect()
        error = {"error": "The lock is offline.", "code": "fad107"}
        with Server(reply(503, error)), self.assertLogs("kisi", "ERROR") as logs:
            self.assertIsNone(ks.lock.unlock_lock(1))
        self.assertIn("The lock is offline.", logs.output[0])

    def test_failure_can_raise(self):
        ks = connect(raise_errors=True)
        with Server(reply(503, {"error": "Offline", "code": "fad107"})):
            with self.assertRaises(kisi.KisiError) as caught:
                ks.lock.unlock_lock(1)
        self.assertEqual((caught.exception.status_code, caught.exception.code), (503, "fad107"))
        for name in ("place.fetch_places", "camera.fetch_cameras"):
            with Server(reply(404)), self.assertRaises(kisi.KisiError):
                find(ks, name)()

    def test_other_problems(self):
        ks = connect(raise_errors=True)
        for answer in (requests.ReadTimeout("x"), reply(200, b"<html>"), reply(302, headers={"Location": "/x"})):
            with self.subTest(answer), Server(answer) as server, self.assertRaises(kisi.KisiError):
                ks.team.create_team("QA")
            self.assertEqual(len(server.requests), 1)

    def test_secrets_stay_out_of_messages(self):
        ks = connect()
        for answer in (requests.ConnectionError("https://api.kisi.io/?token=card-secret"), reply(404)):
            with Server(answer), self.assertLogs("kisi") as logs:
                ks.card.fetch_cards(token="card-secret")
                ks.reader.assign_reader("card-secret", "Door", 1)
            self.assertNotIn("secret", "".join(logs.output))

    def test_ids_are_escaped(self):
        ks = connect()
        with Server(reply(204)) as server:
            ks.user.delete_user("1/../../locks?x")
        self.assertEqual(urlsplit(server.requests[0].url).path, "/users/1%2F..%2F..%2Flocks%3Fx")
        for value in ("", "..", None):
            with Server(reply(204)) as server, self.assertRaises(ValueError):
                ks.user.delete_user(value)
            self.assertEqual(server.requests, [])

    def test_importing_does_not_change_logging(self):
        for path in Path(kisi.__file__).parent.glob("*.py"):
            source = path.read_text(encoding="utf8")
            self.assertNotIn("basicConfig", source)
            self.assertNotIn("print(", source)

    def test_old_module(self):
        with self.assertWarns(DeprecationWarning):
            from kisi.kisi_old import Connect, LockAction
        self.assertIs(Connect, kisi.Connect)
        self.assertEqual(LockAction("key").api_key, "key")


class FetchAllTest(unittest.TestCase):
    def test_pages(self):
        ks = connect()
        with Server(reply(body=[1, 2]), reply(body=[3])) as server:
            self.assertEqual(list(ks.fetch_all(ks.user.fetch_users, page_size=2, group_id=7)), [1, 2, 3])
        queries = [dict(parse_qsl(urlsplit(request.url).query)) for request in server.requests]
        self.assertEqual(queries, [{"group_id": "7", "limit": "2", "offset": o} for o in ("0", "2")])

    def test_failure_does_not_look_like_the_end(self):
        ks = connect()
        with Server(reply(body=[1, 2]), reply(503)), self.assertLogs("kisi"):
            with self.assertRaises(kisi.KisiError):
                list(ks.fetch_all(ks.place.fetch_places, page_size=2))


class ReadmeTest(unittest.TestCase):
    README = (HERE.parent / "README.md").read_text(encoding="utf8")

    def test_lists_exactly_the_functions_that_exist(self):
        table = self.README.split("## Everything it covers", 1)[1].split("\n## ", 1)[0]
        listed = set()
        for part, functions in re.findall(r"^\| `ks\.(\w+)` \| (.*) \|$", table, re.M):
            listed |= {f"{part}.{name}" for name in re.findall(r"`(\w+)`", functions)}
        self.assertEqual(listed, public_functions(connect()))

    def test_examples_run(self):
        blocks = re.findall(r"```python\n(.*?)```", self.README, re.S)
        self.assertGreater(len(blocks), 4)
        names = {}

        class Any(Server):
            def send(self, adapter, request, **options):
                item = {"id": 1, "name": "x", "email": "a@b.c"}
                single = re.search(r"/\d+$", urlsplit(request.url).path)
                self.replies = [reply(body=item if request.method != "GET" or single else [item])]
                return super().send(adapter, request, **options)

        with Any(), mock.patch("builtins.print"):
            for block in blocks:
                with self.subTest(block):
                    exec(compile(block, "README", "exec"), names)


if __name__ == "__main__":
    unittest.main()
