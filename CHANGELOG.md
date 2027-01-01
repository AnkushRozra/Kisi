# Changelog

## 2.0

Fixed

- Camera functions send the login the way Kisi's API reference asks for. Before, they sent a different kind.
- Card functions can be used. They existed, but `Connect` did not offer them.
- `fetch_current_user`, `update_current_user` and `delete_current_user` use the right address.
- Updates, deletes and lockdowns that worked are no longer logged as errors. They return `True`.
- `register_user` sends the token where Kisi expects it.
- `create_camera` no longer sends empty values that Kisi refuses, and `update_camera` no longer changes settings you did not pass.
- True and false filters are written the way Kisi reads them.
- Lock functions and the login check have a timeout.
- Card and device tokens no longer appear in log messages.
- IDs are escaped before they are put in a URL.
- Importing the library no longer changes your program's logging settings, and nothing is printed.

Added

- Places, floors, elevators, readers, controllers, terminals, wireless locks, teams, roles, role assignments, guests, invites, group links and group access, card assignments, schedules, holidays, presences, events, reports, favorites, logins, organization details, integrations and CSV imports. The README has the full list.
- `first_to_arrive` and `last_to_leave` for locks. The location is now optional in `unlock_lock`.
- `fetch_all` to go through every page of a list.
- `raise_errors=True` to get a `KisiError` with Kisi's own error code, and a `timeout` option.
- Automated tests.

Deprecated

- `update_card`, because Kisi has deprecated it.
- The `kisi.kisi_old` module.
