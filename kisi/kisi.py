"""Python client for the Kisi API. Reference: https://api.kisi.io/docs/"""
import warnings

from .base import BASE_URL, AuthenticationError, BaseAction, KisiError
from .resources import RESOURCES


class UserAction(BaseAction):
    def fetch_users(self, confirmed=None, group_id=None, ids=None, limit=50, offset=0, place_id=None,
                    query=None, sort=None, user_id=None, email=None):
        """Fetch users."""
        params = {
            "confirmed": confirmed,
            "group_id": group_id,
            "ids": ids,
            "limit": limit,
            "offset": offset,
            "place_id": place_id,
            "query": query,
            "sort": sort,
            "user_id": user_id,
            "email": email,
        }
        return self._request("GET", "users", params=params)

    def create_user(self, name, email, image=None, send_emails=None, confirm=None, access_enabled=None,
                    password_flow_enabled=None, metadata=None, notes=None):
        """Create user."""
        user = {
            "name": name,
            "email": email,
            "image": image,
            "send_emails": send_emails,
            "confirm": confirm,
            "access_enabled": access_enabled,
            "password_flow_enabled": password_flow_enabled,
            "metadata": metadata,
            "notes": notes,
        }
        return self._request("POST", "users", data={"user": self._clean_params(user)})

    def fetch_user(self, user_id):
        """Fetch user."""
        return self._request("GET", f"users/{self._id(user_id)}")

    def update_user(self, user_id, name=None, image=None, access_enabled=None, password_flow_enabled=None,
                    metadata=None, notes=None):
        """Update user."""
        user = {
            "name": name,
            "image": image,
            "access_enabled": access_enabled,
            "password_flow_enabled": password_flow_enabled,
            "metadata": metadata,
            "notes": notes,
        }
        return self._request(
            "PATCH", f"users/{self._id(user_id)}", data={"user": self._clean_params(user)}
        )

    def delete_user(self, user_id):
        """Delete user."""
        return self._request("DELETE", f"users/{self._id(user_id)}")

    def fetch_current_user(self):
        """Fetch the user the API key belongs to."""
        return self._request("GET", "user")

    def update_current_user(self, name=None, image=None, last_read_at=None, locale=None, current_password=None,
                            password=None, password_confirmation=None):
        """Update the user the API key belongs to."""
        user = {
            "name": name,
            "image": image,
            "last_read_at": last_read_at,
            "locale": locale,
            "current_password": current_password,
            "password": password,
            "password_confirmation": password_confirmation,
        }
        return self._request("PATCH", "user", data={"user": self._clean_params(user)})

    def delete_current_user(self):
        """Delete the user the API key belongs to, which is your own account."""
        return self._request("DELETE", "user")

    def register_user(self, name, email, password, terms_and_conditions, token=None, image=None):
        """Register user.

        Kisi now requires token, the authentication token from an invitation. It
        identifies the user, so email is only sent when there is no token.
        """
        user = {
            "name": name,
            "email": None if token else email,
            "password": password,
            "terms_and_conditions": terms_and_conditions,
            "image": image,
        }
        data = {"user": self._clean_params(user)}
        if token:
            data["token"] = token
        return self._request("POST", "users/sign_up", data=data)


class GroupAction(BaseAction):
    def fetch_groups(self, ids=None, query=None, limit=10, offset=0, scope=None, place_id=None,
                     elevator_stop_id=None, lock_id=None, sort=None):
        """Fetch groups."""
        params = {
            "ids": ids,
            "query": query,
            "limit": limit,
            "offset": offset,
            "scope": scope,
            "place_id": place_id,
            "elevator_stop_id": elevator_stop_id,
            "lock_id": lock_id,
            "sort": sort,
        }
        return self._request("GET", "groups", params=params)

    def create_group(self, name, description=None, place_id=None, login_enabled=False,
                     geofence_restriction_enabled=False, primary_device_restriction_enabled=False,
                     managed_device_restriction_enabled=False, reader_restriction_enabled=False,
                     time_restriction_enabled=False, **fields):
        """Create group.

        Extra fields: time_restriction_time_zone, proximity_restriction_enabled,
        tap_to_access_restriction_enabled.
        """
        group = {
            "name": name,
            "description": description,
            "place_id": place_id,
            "login_enabled": login_enabled,
            "geofence_restriction_enabled": geofence_restriction_enabled,
            "primary_device_restriction_enabled": primary_device_restriction_enabled,
            "managed_device_restriction_enabled": managed_device_restriction_enabled,
            "reader_restriction_enabled": reader_restriction_enabled,
            "time_restriction_enabled": time_restriction_enabled,
            **fields,
        }
        return self._request("POST", "groups", data={"group": group})

    def fetch_group(self, group_id):
        """Fetch group."""
        return self._request("GET", f"groups/{self._id(group_id)}")

    def update_group(self, group_id, name=None, description=None, login_enabled=None,
                     geofence_restriction_enabled=None, primary_device_restriction_enabled=None,
                     managed_device_restriction_enabled=None, reader_restriction_enabled=None,
                     time_restriction_enabled=None, **fields):
        """Update group.

        Extra fields: time_restriction_time_zone, proximity_restriction_enabled,
        tap_to_access_restriction_enabled.
        """
        group = {
            "name": name,
            "description": description,
            "login_enabled": login_enabled,
            "geofence_restriction_enabled": geofence_restriction_enabled,
            "primary_device_restriction_enabled": primary_device_restriction_enabled,
            "managed_device_restriction_enabled": managed_device_restriction_enabled,
            "reader_restriction_enabled": reader_restriction_enabled,
            "time_restriction_enabled": time_restriction_enabled,
        }
        data = {"group": {**self._clean_params(group), **fields}}
        return self._request("PATCH", f"groups/{self._id(group_id)}", data=data)

    def delete_group(self, group_id):
        """Delete group."""
        return self._request("DELETE", f"groups/{self._id(group_id)}")


class CardAction(BaseAction):
    def fetch_cards(self, card_id=None, card_number=None, facility_code=None, ids=None, limit=10, offset=0,
                    sort=None, token=None, uid=None, user_id=None, status=None, data_block_value=None):
        """Fetch cards. status is "activated", "deactivated" or "unassigned"."""
        params = {
            "card_id": card_id,
            "card_number": card_number,
            "facility_code": facility_code,
            "ids": ids,
            "limit": limit,
            "offset": offset,
            "sort": sort,
            "token": token,
            "uid": uid,
            "user_id": user_id,
            "status": status,
            "data_block_value": data_block_value,
        }
        return self._request("GET", "cards", params=params)

    def create_card(self, token=None, card_type=None, **fields):
        """Create card.

        token is for Kisi's own (Mifare Desfire) cards. Other card types use some of
        these extra fields instead: uid, data_block_value, facility_code,
        card_number, card_id, oem, length, validity_window.
        """
        card = self._clean_params({"token": token, "type": card_type})
        return self._request("POST", "cards", data={"card": {**card, **fields}})

    def fetch_card(self, card_id):
        """Fetch card."""
        return self._request("GET", f"cards/{self._id(card_id)}")

    def delete_card(self, card_id):
        """Delete card."""
        return self._request("DELETE", f"cards/{self._id(card_id)}")

    def update_card(self, card_id, two_factor_pin=None, send_two_factor_pin_notification=None):
        """Update card. Kisi will remove this: use card_assignment.update_card_assignment()."""
        warnings.warn(
            "Kisi has deprecated updating cards. Use card_assignment.update_card_assignment().",
            DeprecationWarning,
            stacklevel=2,
        )
        card = {
            "two_factor_pin": two_factor_pin,
            "send_two_factor_pin_notification": send_two_factor_pin_notification,
        }
        return self._request(
            "PATCH", f"cards/{self._id(card_id)}", data={"card": self._clean_params(card)}
        )


class CalendarAction(BaseAction):
    def fetch_summary(self, around, consequence, elevator_stop_id=None, group_id=None, lock_id=None):
        """Fetch what the schedules of a lock, group or elevator stop do in a time range.

        around is an ISO 8601 range such as "2026-03-09T13:00:00Z/2026-03-10T15:30:00Z".
        consequence is "allow", "first_to_arrive", "permit" or "unlock".
        """
        params = {
            "around": around,
            "consequence": consequence,
            "elevator_stop_id": elevator_stop_id,
            "group_id": group_id,
            "lock_id": lock_id,
        }
        return self._request("GET", "calendar/summary", params=params)


class CameraAction(BaseAction):
    def __init__(self, base_url, api_key, timeout=10, raise_errors=False):
        super().__init__(api_key, timeout, raise_errors, base_url)

    def fetch_cameras(self, floor_id=None, ids=None, place_id=None, sort="name", status=None,
                      limit=None, offset=None):
        """Fetch cameras. status is "online" or "offline"."""
        params = {
            "ids": ids,
            "floor_id": floor_id,
            "place_id": place_id,
            "sort": sort,
            "status": status,
            "limit": limit,
            "offset": offset,
        }
        return self._request("GET", "cameras", params=params)

    def create_camera(self, lock_id=None, remote_id=None, name=None, clip_duration=None, description=None,
                      enabled=True, number_of_snapshots=None, supports_thumbnails=True, place_id=None,
                      snapshot_offset=None, supports_clips=True, supports_images=True, metadata=None):
        """Create camera. Kisi requires remote_id and place_id."""
        camera = {
            "clip_duration": clip_duration,
            "description": description,
            "enabled": enabled,
            "lock_id": lock_id,
            "name": name,
            "number_of_snapshots": number_of_snapshots,
            "place_id": place_id,
            "remote_id": remote_id,
            "snapshot_offset": snapshot_offset,
            "supports_clips": supports_clips,
            "supports_images": supports_images,
            "supports_thumbnails": supports_thumbnails,
            "metadata": metadata,
        }
        return self._request("POST", "cameras", data={"camera": self._clean_params(camera)})

    def fetch_camera(self, camera_id):
        """Fetch a camera."""
        return self._request("GET", f"cameras/{self._id(camera_id)}")

    def update_camera(self, camera_id, clip_duration=None, description=None, lock_id=None, name=None,
                      number_of_snapshots=None, snapshot_offset=None, supports_clips=None, supports_images=None,
                      supports_thumbnails=None, enabled=None, metadata=None, status=None):
        """Update a camera. Only the values you pass are changed."""
        camera = {
            "clip_duration": clip_duration,
            "description": description,
            "enabled": enabled,
            "lock_id": lock_id,
            "name": name,
            "number_of_snapshots": number_of_snapshots,
            "snapshot_offset": snapshot_offset,
            "supports_clips": supports_clips,
            "supports_images": supports_images,
            "supports_thumbnails": supports_thumbnails,
            "metadata": metadata,
            "status": status,
        }
        return self._request(
            "PATCH", f"cameras/{self._id(camera_id)}", data={"camera": self._clean_params(camera)}
        )

    def delete_camera(self, camera_id):
        """Delete a camera."""
        return self._request("DELETE", f"cameras/{self._id(camera_id)}")

    def fetch_video_link(self, camera_id, timestamp=None):
        """Fetch a link to a camera's video. Kisi's API reference no longer lists this."""
        return self._request(
            "GET", f"cameras/{self._id(camera_id)}/video_link", params={"timestamp": timestamp}
        )


class LockAction(BaseAction):
    def fetch_locks(self, **params):
        """Fetch locks.

        Filters: ids, query, floor_id, place_id, limit, offset, configured, online,
        unlocked, locked_down, favorite, sort.
        """
        return self._request("GET", "locks", params=params)

    def create_lock(self, name, place_id, **params):
        """Create lock.

        Extra fields: description, latitude, longitude, geofence_restriction_enabled,
        proximity_restriction_enabled, reader_restriction_enabled,
        time_restriction_enabled, order_id, floor_id, favorite.
        """
        data = {"lock": {"name": name, "place_id": place_id, **params}}
        return self._request("POST", "locks", data=data)

    def fetch_lock(self, lock_id, **params):
        """Fetch lock."""
        return self._request("GET", f"locks/{self._id(lock_id)}", params=params)

    def update_lock(self, lock_id, **params):
        """Update lock. Takes the same fields as create_lock, except place_id."""
        return self._request(
            "PATCH", f"locks/{self._id(lock_id)}", data={"lock": self._clean_params(params)}
        )

    def delete_lock(self, lock_id):
        """Delete lock."""
        return self._request("DELETE", f"locks/{self._id(lock_id)}")

    def unlock_lock(self, lock_id, latitude=None, longitude=None, proximity_proof=None):
        """Unlock lock.

        The location is only needed for locks with a geofence restriction.
        """
        data = {"lock": {"proximity_proof": proximity_proof}}
        if latitude is not None and longitude is not None:
            data["context"] = {"location": {"latitude": latitude, "longitude": longitude}}
        return self._request("POST", f"locks/{self._id(lock_id)}/unlock", data=data)

    def lock_down_lock(self, lock_id):
        """Lock down lock."""
        return self._request("POST", f"locks/{self._id(lock_id)}/lock_down")

    def cancel_lockdown(self, lock_id):
        """Cancel lockdown of lock."""
        return self._request("POST", f"locks/{self._id(lock_id)}/cancel_lockdown")

    def first_to_arrive(self, lock_id):
        """Activate first to arrive side effects."""
        return self._request("POST", f"locks/{self._id(lock_id)}/first_to_arrive")

    def last_to_leave(self, lock_id):
        """Reset first to arrive and disable scheduled unlock side effects."""
        return self._request("POST", f"locks/{self._id(lock_id)}/last_to_leave")


class Connect:
    """A connection to Kisi.

    Each part of the API is an attribute, such as ks.user or ks.lock. By default a
    failed request is logged and returns None. Pass raise_errors=True to get a
    KisiError instead.
    """

    def __init__(self, api_key, timeout=10, raise_errors=False):
        self.base_url = BASE_URL
        self.api_key = api_key
        options = {"timeout": timeout, "raise_errors": raise_errors}

        self._authenticate(BaseAction(api_key, timeout))

        self.group = GroupAction(api_key, **options)
        self.calendar = CalendarAction(api_key, **options)
        self.camera = CameraAction(self.base_url, api_key, **options)
        self.lock = LockAction(api_key, **options)
        self.user = UserAction(api_key, **options)
        self.card = CardAction(api_key, **options)
        for name, action in RESOURCES.items():
            setattr(self, name, action(api_key, **options))

    @staticmethod
    def _authenticate(action):
        """Checks the API key."""
        try:
            action._send("GET", "organizations")
        except AuthenticationError as e:
            raise AuthenticationError(
                f"Authentication failed: {e}", e.status_code, e.code, e.response
            ) from None

    @staticmethod
    def fetch_all(function, page_size=250, **filters):
        """Yields every item of a list, one page at a time.

        For example: for user in ks.fetch_all(ks.user.fetch_users, group_id=1)
        """
        offset = 0
        while True:
            page = function(limit=page_size, offset=offset, **filters)
            if not isinstance(page, list):
                # Stopping quietly would look like the end of the list
                raise KisiError(f"Could not fetch the page at offset {offset}")
            yield from page
            if len(page) < page_size:
                return
            offset += page_size
