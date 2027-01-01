import logging
from urllib.parse import quote

import requests

logger = logging.getLogger(__name__)
logger.addHandler(logging.NullHandler())

BASE_URL = "https://api.kisi.io"


class KisiError(Exception):
    """A request to Kisi failed.

    status_code is the HTTP status, or None when there was no answer at all.
    code is Kisi's own error code, such as "afc496" for "Access denied.".
    response is the requests.Response, or None.
    """

    def __init__(self, message, status_code=None, code=None, response=None):
        super().__init__(message)
        self.status_code = status_code
        self.code = code
        self.response = response


class AuthenticationError(KisiError):
    """Kisi did not accept the API key."""


def _query(params):
    """Drops empty values and writes booleans the way Kisi reads them."""
    return {
        key: str(value).lower() if isinstance(value, bool) else value
        for key, value in (params or {}).items()
        if value is not None
    }


class BaseAction:
    def __init__(self, api_key, timeout=10, raise_errors=False, base_url=BASE_URL):
        self.api_key = api_key
        self.timeout = timeout
        self.raise_errors = raise_errors
        self.base_url = base_url.rstrip("/")

    @staticmethod
    def _id(value):
        """Escapes one part of a URL path."""
        text = str(value)
        if text in ("", ".", "..", "None"):
            raise ValueError(f"{value!r} is not a valid ID")
        return quote(text, safe="")

    @staticmethod
    def _clean_params(params):
        """Remove None values from the parameters."""
        return {key: value for key, value in params.items() if value is not None}

    def _send(self, method, endpoint, params=None, data=None):
        # Some paths and queries hold tokens, so messages only name the first part
        name = f"{method} /{endpoint.split('/')[0]}"
        headers = {"Accept": "application/json", "Authorization": f"KISI-LOGIN {self.api_key}"}
        try:
            response = requests.request(
                method,
                f"{self.base_url}/{endpoint}",
                headers=headers,
                params=_query(params),
                json=data,
                timeout=self.timeout,
                allow_redirects=False,  # following one would turn a POST into a GET
            )
        except requests.RequestException as e:
            # The original error can show the URL, so it is left out
            raise KisiError(f"{name} failed: {type(e).__name__}") from None
        try:
            body = response.json() if response.content.strip() else None
        except ValueError:
            body = None
            if response.status_code < 300:
                raise KisiError(
                    f"{name} did not return JSON", response.status_code, None, response
                ) from None
        if response.status_code >= 300:
            details = body if isinstance(body, dict) else {}
            reason = details.get("error") or response.reason or "no details"
            error = AuthenticationError if response.status_code == 401 else KisiError
            raise error(
                f"{name} failed: {reason} (HTTP {response.status_code})",
                response.status_code,
                details.get("code"),
                response,
            )
        return body

    def _request(self, method, endpoint, params=None, data=None):
        """Returns Kisi's answer, or True when the request worked and the answer is empty.

        When it failed, logs the reason and returns None, or raises KisiError if
        raise_errors is on.
        """
        try:
            body = self._send(method, endpoint, params, data)
        except KisiError as e:
            if self.raise_errors:
                raise
            logger.error("%s", e)
            return None
        return True if body is None else body
