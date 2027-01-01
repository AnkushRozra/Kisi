# Kisi

A Python library for the [Kisi](https://www.getkisi.com) access control API. Manage doors, people, groups, cards, schedules and more from your own code.

It is an unofficial library, not made by Kisi.

[![Downloads](https://static.pepy.tech/badge/kisi)](https://pepy.tech/project/kisi)

Request a feature or suggestion: https://forms.gle/efGD5DuTpWsX96GG7

## Install

```console
pip install kisi
```

Needs Python 3.8 or later.

## Log in

Make an API key in your [Kisi account](https://web.kisi.io/user/api), then:

```python
import kisi

ks = kisi.Connect("your_kisi_api_key")
```

`Connect` checks the key straight away and raises `kisi.AuthenticationError` if Kisi does not accept it. It has two options:

```python
ks = kisi.Connect("your_kisi_api_key", timeout=10, raise_errors=True)
```

- `timeout`: how many seconds to wait for Kisi. 10 if you leave it out.
- `raise_errors`: see [Errors](#errors). Recommended for new code.

## Examples

Each part of Kisi has its own name on `ks`, such as `ks.user` or `ks.lock`.

Doors:

```python
for lock in ks.lock.fetch_locks(place_id=1):
    print(lock["id"], lock["name"])

ks.lock.unlock_lock(lock_id=12)
ks.lock.lock_down_lock(lock_id=12)
ks.lock.cancel_lockdown(lock_id=12)
```

If a lock only opens nearby, send your location: `ks.lock.unlock_lock(12, latitude=52.5, longitude=13.4)`.

People:

```python
user = ks.user.create_user(name="Jane Doe", email="jane@example.com")
ks.user.update_user(user["id"], name="Jane Smith")
ks.user.delete_user(user["id"])
```

Groups, and who can open what:

```python
for role in ks.role.fetch_roles():
    print(role["id"])  # the roles you can give people

group = ks.group.create_group(name="Engineering", place_id=1)
ks.group_lock.create_group_lock(group_id=group["id"], lock_id=12)
ks.role_assignment.create_role_assignment(
    applies_to_type="Group",
    applies_to_id=group["id"],
    assignee_type="User",
    assignee_id=34,
    role_id="one_of_the_role_ids",
)
```

Cards:

```python
cards = ks.card.fetch_cards(status="unassigned")
ks.card_assignment.create_card_assignment(assignee_type="User", assignee_id=34, card_id=cards[0]["id"])
```

Cameras:

```python
camera = ks.camera.create_camera(remote_id="camera_001", place_id=1, name="Lobby")
ks.camera.update_camera(camera["id"], name="Main lobby")
```

Long lists. Kisi sends lists in pages. `fetch_all` goes through all of them:

```python
for user in ks.fetch_all(ks.user.fetch_users, group_id=5):
    print(user["email"])
```

It works with every function that accepts `limit` and `offset`.

## What the functions return

- Kisi's own answer, as a dict or list.
- `True` if the request worked and Kisi had nothing to send back. Updates and deletes do this.
- `None` if the request failed and `raise_errors` is off.

Functions with extra fields pass them to Kisi as they are. The accepted names are in each function's help, for example `help(ks.lock.create_lock)`.

## Errors

With `raise_errors=True`, a failed request raises `KisiError`:

```python
try:
    ks.lock.unlock_lock(12)
except kisi.KisiError as error:
    print(error.status_code, error.code, error)
```

- `status_code` is the HTTP status, or `None` if there was no answer.
- `code` is Kisi's own code. Their [API reference](https://api.kisi.io/docs/) lists them.
- `AuthenticationError` is a `KisiError` for an API key that Kisi does not accept.

Without it, a failed request writes the reason to the `kisi` logger and returns `None`. This is how earlier versions worked, so it is still the default.

An empty or impossible ID raises `ValueError`, and nothing is sent.

Kisi allows 5 requests per second for each user, and answers with status 429 above that.

## Everything it covers

| Part | Functions |
| --- | --- |
| `ks.user` | `fetch_users`, `create_user`, `fetch_user`, `update_user`, `delete_user`, `fetch_current_user`, `update_current_user`, `delete_current_user`, `register_user` |
| `ks.group` | `fetch_groups`, `create_group`, `fetch_group`, `update_group`, `delete_group` |
| `ks.card` | `fetch_cards`, `create_card`, `fetch_card`, `update_card`, `delete_card` |
| `ks.calendar` | `fetch_summary` |
| `ks.camera` | `fetch_cameras`, `create_camera`, `fetch_camera`, `update_camera`, `delete_camera`, `fetch_video_link` |
| `ks.lock` | `fetch_locks`, `create_lock`, `fetch_lock`, `update_lock`, `delete_lock`, `unlock_lock`, `lock_down_lock`, `cancel_lockdown`, `first_to_arrive`, `last_to_leave` |
| `ks.place` | `fetch_places`, `create_place`, `fetch_place`, `update_place`, `delete_place`, `lock_down_place`, `cancel_place_lockdown` |
| `ks.floor` | `fetch_floors`, `create_floor`, `fetch_floor`, `update_floor` |
| `ks.elevator` | `fetch_elevators`, `create_elevator`, `fetch_elevator`, `update_elevator`, `delete_elevator` |
| `ks.elevator_stop` | `fetch_elevator_stops`, `create_elevator_stop`, `fetch_elevator_stop`, `update_elevator_stop`, `delete_elevator_stop`, `lock_down_elevator_stop`, `cancel_elevator_stop_lockdown` |
| `ks.camera_lock` | `fetch_camera_locks`, `create_camera_lock`, `delete_camera_lock` |
| `ks.card_assignment` | `fetch_card_assignments`, `create_card_assignment`, `fetch_card_assignment`, `update_card_assignment`, `delete_card_assignment`, `activate_card_assignment`, `deactivate_card_assignment`, `activate_card_assignment_with_token` |
| `ks.controller` | `fetch_controllers`, `fetch_controller`, `update_controller`, `assign_controller`, `deassign_controller`, `reboot_controller` |
| `ks.reader` | `fetch_readers`, `fetch_reader`, `update_reader`, `assign_reader`, `deassign_reader`, `reboot_reader`, `reset_reader_tamper` |
| `ks.terminal` | `fetch_terminals`, `create_terminal`, `fetch_terminal`, `update_terminal`, `delete_terminal`, `trigger_terminal` |
| `ks.wireless_lock` | `fetch_wireless_locks` |
| `ks.event` | `create_event_set`, `fetch_event_set`, `fetch_event_types` |
| `ks.favorite` | `fetch_favorites`, `create_favorite`, `delete_favorite` |
| `ks.group_link` | `fetch_group_links`, `create_group_link`, `delete_group_link` |
| `ks.group_lock` | `fetch_group_locks`, `create_group_lock`, `fetch_group_lock`, `delete_group_lock` |
| `ks.group_elevator_stop` | `fetch_group_elevator_stops`, `create_group_elevator_stop`, `fetch_group_elevator_stop`, `delete_group_elevator_stop` |
| `ks.group_terminal` | `fetch_group_terminals`, `create_group_terminal`, `fetch_group_terminal`, `delete_group_terminal` |
| `ks.group_zone` | `fetch_group_zones`, `create_group_zone`, `fetch_group_zone`, `delete_group_zone` |
| `ks.guest` | `fetch_guests`, `create_guest`, `fetch_guest`, `delete_guest` |
| `ks.invite` | `create_invite` |
| `ks.role` | `fetch_roles`, `fetch_role` |
| `ks.role_assignment` | `fetch_role_assignments`, `create_role_assignment`, `fetch_role_assignment`, `update_role_assignment`, `delete_role_assignment` |
| `ks.team` | `fetch_teams`, `create_team`, `fetch_team`, `update_team`, `delete_team` |
| `ks.team_membership` | `fetch_team_memberships`, `create_team_membership`, `fetch_team_membership`, `delete_team_membership` |
| `ks.schedule` | `fetch_schedules`, `create_schedule`, `fetch_schedule`, `update_schedule`, `delete_schedule` |
| `ks.holiday` | `fetch_holiday_regions`, `fetch_holidays` |
| `ks.presence` | `fetch_presences` |
| `ks.report` | `fetch_reports`, `create_report`, `fetch_report`, `delete_report`, `fetch_report_download_url` |
| `ks.scheduled_report` | `fetch_scheduled_reports`, `create_scheduled_report`, `fetch_scheduled_report`, `update_scheduled_report`, `delete_scheduled_report` |
| `ks.organization` | `fetch_organizations`, `fetch_public_organization`, `fetch_current_organization`, `update_current_organization`, `fetch_organization_settings`, `fetch_organization_dashboard`, `fetch_subscription` |
| `ks.login` | `fetch_logins`, `delete_login`, `fetch_current_login`, `update_current_login`, `delete_current_login`, `delete_other_logins` |
| `ks.integration` | `fetch_integrations`, `create_integration`, `fetch_integration`, `update_integration`, `delete_integration` |
| `ks.csv_import` | `create_csv_user_import`, `fetch_csv_user_import`, `create_csv_card_import`, `fetch_csv_card_import`, `create_signed_upload_url` |
| `ks.controller_wiring` | `fetch_controller_inputs`, `fetch_controller_input_connections`, `create_controller_input_connection`, `fetch_controller_input_connection`, `update_controller_input_connection`, `delete_controller_input_connection`, `fetch_controller_relays`, `fetch_controller_relay_connections`, `create_controller_relay_connection`, `fetch_controller_relay_connection`, `update_controller_relay_connection`, `delete_controller_relay_connection`, `fetch_controller_wiegands`, `fetch_controller_wiegand_connections`, `create_controller_wiegand_connection`, `fetch_controller_wiegand_connection`, `update_controller_wiegand_connection`, `delete_controller_wiegand_connection` |

`ks.fetch_all` works with all of the lists.

`delete_current_user` deletes your own account. `delete_current_login` ends the login that your API key belongs to.

Left out on purpose: resetting passwords, two-factor setup, making logins from a password, transferring an organization and its certificates, and functions that Kisi has marked as deprecated (`members`, `shares`, and assigning cards without `card_assignment`).

The functions are checked against Kisi's official API description, using a simulated server. They were not tested with a live Kisi account.

## What changed in 2.0

Your existing calls keep working. These details are different:

- Updates and deletes that worked return `True`. Before, they returned `None`, the same as a failure.
- `update_camera` only changes what you pass. Before, it also switched the camera and its image options on.
- `fetch_current_user`, `update_current_user` and `delete_current_user` now reach the right address. They always failed before, so check that you really want any `delete_current_user` call in your code.
- `update_card` still works, but Kisi has deprecated it. Use `ks.card_assignment.update_card_assignment`.
- `kisi.kisi_old` now gives you the current functions and a warning. Import from `kisi` instead.
- The library no longer changes your program's logging settings.

All changes are in the [changelog](https://github.com/AnkushRozra/Kisi/blob/main/CHANGELOG.md).

## License

MIT
