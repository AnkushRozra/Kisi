"""The parts of the Kisi API that were added in version 2.0."""
from .base import BaseAction


class PlaceAction(BaseAction):
    def fetch_places(self, ids=None, query=None, limit=None, offset=None, favorite=None, sort=None):
        """Fetch places."""
        return self._request(
            "GET",
            "places",
            params={
                "ids": ids,
                "query": query,
                "limit": limit,
                "offset": offset,
                "favorite": favorite,
                "sort": sort,
            },
        )

    def create_place(self, name, address, **fields):
        """Create place.

        Extra fields: description, latitude, longitude, image, time_zone.
        """
        return self._request(
            "POST",
            "places",
            data={"place": {"name": name, "address": address, **fields}},
        )

    def fetch_place(self, place_id, favorite=None):
        """Fetch place."""
        return self._request("GET", f"places/{self._id(place_id)}", params={"favorite": favorite})

    def update_place(self, place_id, **fields):
        """Update place.

        Fields: name, description, address, latitude, longitude, image, time_zone.
        """
        return self._request("PATCH", f"places/{self._id(place_id)}", data={"place": {**fields}})

    def delete_place(self, place_id):
        """Delete place."""
        return self._request("DELETE", f"places/{self._id(place_id)}")

    def lock_down_place(self, place_id):
        """Lock down place."""
        return self._request("POST", f"places/{self._id(place_id)}/lock_down")

    def cancel_place_lockdown(self, place_id):
        """Cancel lockdown of place."""
        return self._request("POST", f"places/{self._id(place_id)}/cancel_lockdown")


class FloorAction(BaseAction):
    def fetch_floors(self, place_id, ids=None, query=None, limit=None, offset=None):
        """Fetch floors."""
        return self._request(
            "GET",
            "floors",
            params={
                "place_id": place_id,
                "ids": ids,
                "query": query,
                "limit": limit,
                "offset": offset,
            },
        )

    def create_floor(self, number, name, place_id, **fields):
        """Create floor.

        Extra fields: description.
        """
        return self._request(
            "POST",
            "floors",
            data={"floor": {"number": number, "name": name, "place_id": place_id, **fields}},
        )

    def fetch_floor(self, floor_id):
        """Fetch floor."""
        return self._request("GET", f"floors/{self._id(floor_id)}")

    def update_floor(self, floor_id, **fields):
        """Update floor.

        Fields: number, name, description.
        """
        return self._request("PATCH", f"floors/{self._id(floor_id)}", data={"floor": {**fields}})


class ElevatorAction(BaseAction):
    def fetch_elevators(self, ids=None, place_id=None, query=None, limit=None, offset=None):
        """Fetch elevators."""
        return self._request(
            "GET",
            "elevators",
            params={
                "ids": ids,
                "place_id": place_id,
                "query": query,
                "limit": limit,
                "offset": offset,
            },
        )

    def create_elevator(self, name, place_id, **fields):
        """Create elevator.

        Extra fields: description, integration_id.
        """
        return self._request(
            "POST",
            "elevators",
            data={"elevator": {"name": name, "place_id": place_id, **fields}},
        )

    def fetch_elevator(self, elevator_id):
        """Fetch elevator."""
        return self._request("GET", f"elevators/{self._id(elevator_id)}")

    def update_elevator(self, elevator_id, **fields):
        """Update Elevator.

        Fields: name, description, integration_id.
        """
        return self._request(
            "PATCH",
            f"elevators/{self._id(elevator_id)}",
            data={"elevator": {**fields}},
        )

    def delete_elevator(self, elevator_id):
        """Delete elevator."""
        return self._request("DELETE", f"elevators/{self._id(elevator_id)}")


class ElevatorStopAction(BaseAction):
    def fetch_elevator_stops(
        self, place_id, ids=None, elevator_id=None, floor_id=None, limit=None, offset=None
    ):
        """Fetch elevator stops."""
        return self._request(
            "GET",
            "elevator_stops",
            params={
                "place_id": place_id,
                "ids": ids,
                "elevator_id": elevator_id,
                "floor_id": floor_id,
                "limit": limit,
                "offset": offset,
            },
        )

    def create_elevator_stop(self, elevator_id, floor_id, **fields):
        """Create elevator stop.

        Extra fields: time_restriction_enabled.
        """
        return self._request(
            "POST",
            "elevator_stops",
            data={"elevator_stop": {"elevator_id": elevator_id, "floor_id": floor_id, **fields}},
        )

    def fetch_elevator_stop(self, elevator_stop_id):
        """Fetch elevator stop."""
        return self._request("GET", f"elevator_stops/{self._id(elevator_stop_id)}")

    def update_elevator_stop(self, elevator_stop_id, **fields):
        """Update elevator stop.

        Fields: elevator_id, floor_id, time_restriction_enabled.
        """
        return self._request(
            "PATCH",
            f"elevator_stops/{self._id(elevator_stop_id)}",
            data={"elevator_stop": {**fields}},
        )

    def delete_elevator_stop(self, elevator_stop_id):
        """Delete elevator stop."""
        return self._request("DELETE", f"elevator_stops/{self._id(elevator_stop_id)}")

    def lock_down_elevator_stop(self, elevator_stop_id):
        """Lock down elevator stop."""
        return self._request("POST", f"elevator_stops/{self._id(elevator_stop_id)}/lock_down")

    def cancel_elevator_stop_lockdown(self, elevator_stop_id):
        """Cancel lockdown of elevator stop."""
        return self._request("POST", f"elevator_stops/{self._id(elevator_stop_id)}/cancel_lockdown")


class CameraLockAction(BaseAction):
    def fetch_camera_locks(self, camera_id=None, lock_id=None, limit=None, offset=None):
        """Fetch camera locks."""
        return self._request(
            "GET",
            "camera_locks",
            params={"camera_id": camera_id, "lock_id": lock_id, "limit": limit, "offset": offset},
        )

    def create_camera_lock(self, camera_id, lock_id):
        """Create camera lock."""
        return self._request(
            "POST",
            "camera_locks",
            data={"camera_lock": {"camera_id": camera_id, "lock_id": lock_id}},
        )

    def delete_camera_lock(self, camera_lock_id):
        """Delete camera lock."""
        return self._request("DELETE", f"camera_locks/{self._id(camera_lock_id)}")


class CardAssignmentAction(BaseAction):
    def fetch_card_assignments(
        self, ids=None, assignee_type=None, assignee_id=None, status=None, card_id=None,
        limit=None, offset=None
    ):
        """Fetch card assignments."""
        return self._request(
            "GET",
            "card_assignments",
            params={
                "ids": ids,
                "assignee_type": assignee_type,
                "assignee_id": assignee_id,
                "status": status,
                "card_id": card_id,
                "limit": limit,
                "offset": offset,
            },
        )

    def create_card_assignment(self, assignee_type, assignee_id, card_id, **fields):
        """Create card assignment.

        Extra fields: two_factor_pin, send_two_factor_pin_notification, user_id, guest_id.
        """
        return self._request(
            "POST",
            "card_assignments",
            data={
                "card_assignment": {
                    "assignee_type": assignee_type,
                    "assignee_id": assignee_id,
                    "card_id": card_id,
                    **fields,
                }
            },
        )

    def fetch_card_assignment(self, card_assignment_id):
        """Fetch card assignment."""
        return self._request("GET", f"card_assignments/{self._id(card_assignment_id)}")

    def update_card_assignment(self, card_assignment_id, **fields):
        """Update card assignment.

        Fields: two_factor_pin, send_two_factor_pin_notification.
        """
        return self._request(
            "PATCH",
            f"card_assignments/{self._id(card_assignment_id)}",
            data={"card_assignment": {**fields}},
        )

    def delete_card_assignment(self, card_assignment_id):
        """Delete card assignment."""
        return self._request("DELETE", f"card_assignments/{self._id(card_assignment_id)}")

    def activate_card_assignment(self, card_assignment_id):
        """Activate card assignment by id."""
        return self._request("POST", f"card_assignments/{self._id(card_assignment_id)}/activate")

    def deactivate_card_assignment(self, card_assignment_id):
        """Deactivate card assignment by id."""
        return self._request("POST", f"card_assignments/{self._id(card_assignment_id)}/deactivate")

    def activate_card_assignment_with_token(self, activation_token):
        """Activate card assignment with activation token."""
        return self._request(
            "POST",
            f"card_assignments/{self._id(activation_token)}/activate_with_token",
        )


class ControllerAction(BaseAction):
    def fetch_controllers(
        self, ids=None, query=None, place_id=None, lock_id=None, limit=None, offset=None,
        status=None, sort=None
    ):
        """Fetch controllers."""
        return self._request(
            "GET",
            "controllers",
            params={
                "ids": ids,
                "query": query,
                "place_id": place_id,
                "lock_id": lock_id,
                "limit": limit,
                "offset": offset,
                "status": status,
                "sort": sort,
            },
        )

    def fetch_controller(self, controller_id):
        """Fetch controller."""
        return self._request("GET", f"controllers/{self._id(controller_id)}")

    def update_controller(self, controller_id, **fields):
        """Update controller.

        Fields: name, description, zone_controller.
        """
        return self._request(
            "PATCH",
            f"controllers/{self._id(controller_id)}",
            data={"controller": {**fields}},
        )

    def assign_controller(self, token, name, place_id):
        """Assign a controller by token."""
        return self._request(
            "POST",
            f"controllers/{self._id(token)}/assign",
            data={"controller": {"name": name, "place_id": place_id}},
        )

    def deassign_controller(self, controller_id):
        """Deassign a controller."""
        return self._request("POST", f"controllers/{self._id(controller_id)}/deassign")

    def reboot_controller(self, controller_id):
        """Reboot a controller."""
        return self._request("POST", f"controllers/{self._id(controller_id)}/reboot")


class ReaderAction(BaseAction):
    def fetch_readers(
        self, ids=None, query=None, model=None, place_id=None, lock_id=None, limit=None,
        offset=None, status=None, sort=None
    ):
        """Fetch readers."""
        return self._request(
            "GET",
            "readers",
            params={
                "ids": ids,
                "query": query,
                "model": model,
                "place_id": place_id,
                "lock_id": lock_id,
                "limit": limit,
                "offset": offset,
                "status": status,
                "sort": sort,
            },
        )

    def fetch_reader(self, reader_id):
        """Fetch reader."""
        return self._request("GET", f"readers/{self._id(reader_id)}")

    def update_reader(self, reader_id, **fields):
        """Update reader.

        Fields: blacklist_enabled, bluetooth_range, bluetooth_reauthentication_interval,
        buzzer_enabled, checkout, description, device_unlock_restriction_enabled,
        elevator_id, lock_id, name, rfid_enabled, tamper_enabled, wave_to_unlock_enabled,
        zone_id, terminal_id.
        """
        return self._request("PATCH", f"readers/{self._id(reader_id)}", data={"reader": {**fields}})

    def assign_reader(self, token, name, place_id):
        """Assign a reader by token."""
        return self._request(
            "POST",
            f"readers/{self._id(token)}/assign",
            data={"reader": {"name": name, "place_id": place_id}},
        )

    def deassign_reader(self, reader_id):
        """Deassign a reader."""
        return self._request("POST", f"readers/{self._id(reader_id)}/deassign")

    def reboot_reader(self, reader_id):
        """Reboot a reader."""
        return self._request("POST", f"readers/{self._id(reader_id)}/reboot")

    def reset_reader_tamper(self, reader_id):
        """Reset the tampered state of a reader."""
        return self._request("POST", f"readers/{self._id(reader_id)}/reset_tamper")


class TerminalAction(BaseAction):
    def fetch_terminals(self, ids=None, place_id=None, query=None, limit=None, offset=None):
        """Fetch terminals."""
        return self._request(
            "GET",
            "terminals",
            params={
                "ids": ids,
                "place_id": place_id,
                "query": query,
                "limit": limit,
                "offset": offset,
            },
        )

    def create_terminal(self, name, place_id, **fields):
        """Create terminal.

        Extra fields: description, marketplace_installation_id.
        """
        return self._request(
            "POST",
            "terminals",
            data={"terminal": {"name": name, "place_id": place_id, **fields}},
        )

    def fetch_terminal(self, terminal_id):
        """Fetch terminal."""
        return self._request("GET", f"terminals/{self._id(terminal_id)}")

    def update_terminal(self, terminal_id, **fields):
        """Update terminal.

        Fields: name, description, marketplace_installation_id.
        """
        return self._request(
            "PUT",
            f"terminals/{self._id(terminal_id)}",
            data={"terminal": {**fields}},
        )

    def delete_terminal(self, terminal_id):
        """Delete terminal."""
        return self._request("DELETE", f"terminals/{self._id(terminal_id)}")

    def trigger_terminal(self, terminal_id):
        """Trigger terminal."""
        return self._request("POST", f"terminals/{self._id(terminal_id)}/trigger")


class WirelessLockAction(BaseAction):
    def fetch_wireless_locks(
        self, ids=None, lock_id=None, controller_id=None, limit=None, offset=None
    ):
        """Fetch wireless locks."""
        return self._request(
            "GET",
            "wireless_locks",
            params={
                "ids": ids,
                "lock_id": lock_id,
                "controller_id": controller_id,
                "limit": limit,
                "offset": offset,
            },
        )


class EventAction(BaseAction):
    def create_event_set(self, **fields):
        """Create event set.

        Fields: interval, event_actor_id, event_actor_type, event_authenticated_by_id,
        event_authenticated_by_type, event_object_id, event_object_type, event_place_id,
        event_success, event_sequence, event_type, event_uuid, place_id.
        """
        return self._request("POST", "event_sets", data={"event_set": {**fields}})

    def fetch_event_set(self, event_set_id, limit=None, cursor=None):
        """Fetch event set."""
        return self._request(
            "GET",
            f"event_sets/{self._id(event_set_id)}",
            params={"limit": limit, "cursor": cursor},
        )

    def fetch_event_types(self):
        """Fetch Event Types."""
        return self._request("GET", "events/types")


class FavoriteAction(BaseAction):
    def fetch_favorites(self, limit=None, offset=None, favoritable_type=None, favoritable_id=None):
        """Fetch favorites."""
        return self._request(
            "GET",
            "favorites",
            params={
                "limit": limit,
                "offset": offset,
                "favoritable_type": favoritable_type,
                "favoritable_id": favoritable_id,
            },
        )

    def create_favorite(self, favoritable_type, favoritable_id):
        """Create favorite."""
        return self._request(
            "POST",
            "favorites",
            data={
                "favorite": {
                    "favoritable_type": favoritable_type,
                    "favoritable_id": favoritable_id,
                }
            },
        )

    def delete_favorite(self, favorite_id):
        """Delete favorite."""
        return self._request("DELETE", f"favorites/{self._id(favorite_id)}")


class GroupLinkAction(BaseAction):
    def fetch_group_links(
        self, ids=None, group_id=None, query=None, sort=None, limit=None, offset=None
    ):
        """Fetch group links."""
        return self._request(
            "GET",
            "group_links",
            params={
                "ids": ids,
                "group_id": group_id,
                "query": query,
                "sort": sort,
                "limit": limit,
                "offset": offset,
            },
        )

    def create_group_link(self, group_id, name, **fields):
        """Create group link.

        Extra fields: email, phone, quick_response_code_type, link_enabled, valid_from,
        valid_until.
        """
        return self._request(
            "POST",
            "group_links",
            data={"group_link": {"group_id": group_id, "name": name, **fields}},
        )

    def delete_group_link(self, group_link_id):
        """Delete group link."""
        return self._request("DELETE", f"group_links/{self._id(group_link_id)}")


class GroupLockAction(BaseAction):
    def fetch_group_locks(
        self, group_id, ids=None, lock_id=None, query=None, limit=None, offset=None
    ):
        """Fetch group locks."""
        return self._request(
            "GET",
            "group_locks",
            params={
                "group_id": group_id,
                "ids": ids,
                "lock_id": lock_id,
                "query": query,
                "limit": limit,
                "offset": offset,
            },
        )

    def create_group_lock(self, group_id, lock_id):
        """Create group lock."""
        return self._request(
            "POST",
            "group_locks",
            data={"group_lock": {"group_id": group_id, "lock_id": lock_id}},
        )

    def fetch_group_lock(self, group_lock_id):
        """Fetch group lock."""
        return self._request("GET", f"group_locks/{self._id(group_lock_id)}")

    def delete_group_lock(self, group_lock_id):
        """Delete group lock."""
        return self._request("DELETE", f"group_locks/{self._id(group_lock_id)}")


class GroupElevatorStopAction(BaseAction):
    def fetch_group_elevator_stops(
        self, group_id, ids=None, elevator_stop_id=None, limit=None, offset=None
    ):
        """Fetch group elevator stops."""
        return self._request(
            "GET",
            "group_elevator_stops",
            params={
                "group_id": group_id,
                "ids": ids,
                "elevator_stop_id": elevator_stop_id,
                "limit": limit,
                "offset": offset,
            },
        )

    def create_group_elevator_stop(self, group_id, elevator_stop_id):
        """Create group elevator stop."""
        return self._request(
            "POST",
            "group_elevator_stops",
            params={"group_id": group_id},
            data={"group_elevator_stop": {"elevator_stop_id": elevator_stop_id}},
        )

    def fetch_group_elevator_stop(self, group_elevator_stop_id):
        """Fetch group elevator stop."""
        return self._request("GET", f"group_elevator_stops/{self._id(group_elevator_stop_id)}")

    def delete_group_elevator_stop(self, group_elevator_stop_id):
        """Delete group elevator stop."""
        return self._request("DELETE", f"group_elevator_stops/{self._id(group_elevator_stop_id)}")


class GroupTerminalAction(BaseAction):
    def fetch_group_terminals(
        self, group_id, ids=None, terminal_id=None, query=None, limit=None, offset=None
    ):
        """Fetch group terminals."""
        return self._request(
            "GET",
            "group_terminals",
            params={
                "group_id": group_id,
                "ids": ids,
                "terminal_id": terminal_id,
                "query": query,
                "limit": limit,
                "offset": offset,
            },
        )

    def create_group_terminal(self, group_id, terminal_id):
        """Create group terminal."""
        return self._request(
            "POST",
            "group_terminals",
            data={"group_terminal": {"group_id": group_id, "terminal_id": terminal_id}},
        )

    def fetch_group_terminal(self, group_terminal_id):
        """Fetch group terminal."""
        return self._request("GET", f"group_terminals/{self._id(group_terminal_id)}")

    def delete_group_terminal(self, group_terminal_id):
        """Delete group terminal."""
        return self._request("DELETE", f"group_terminals/{self._id(group_terminal_id)}")


class GroupZoneAction(BaseAction):
    def fetch_group_zones(
        self, group_id, ids=None, zone_id=None, query=None, limit=None, offset=None
    ):
        """Fetch group zones."""
        return self._request(
            "GET",
            "group_zones",
            params={
                "group_id": group_id,
                "ids": ids,
                "zone_id": zone_id,
                "query": query,
                "limit": limit,
                "offset": offset,
            },
        )

    def create_group_zone(self, group_id, zone_id):
        """Create group zone."""
        return self._request(
            "POST",
            "group_zones",
            data={"group_zone": {"group_id": group_id, "zone_id": zone_id}},
        )

    def fetch_group_zone(self, group_zone_id):
        """Fetch group zone."""
        return self._request("GET", f"group_zones/{self._id(group_zone_id)}")

    def delete_group_zone(self, group_zone_id):
        """Delete group zone."""
        return self._request("DELETE", f"group_zones/{self._id(group_zone_id)}")


class GuestAction(BaseAction):
    def fetch_guests(self, ids=None, query=None, limit=None, offset=None):
        """Fetch guests."""
        return self._request(
            "GET",
            "guests",
            params={"ids": ids, "query": query, "limit": limit, "offset": offset},
        )

    def create_guest(self, name, **fields):
        """Create guest.

        Extra fields: email, phone_number.
        """
        return self._request("POST", "guests", data={"guest": {"name": name, **fields}})

    def fetch_guest(self, guest_id):
        """Fetch guest."""
        return self._request("GET", f"guests/{self._id(guest_id)}")

    def delete_guest(self, guest_id):
        """Delete guest."""
        return self._request("DELETE", f"guests/{self._id(guest_id)}")


class InviteAction(BaseAction):
    def create_invite(self, invites_to_type, invites_to_id, invitee, **fields):
        """Create invite.

        Extra fields: notify, access_key, role_assignment.
        """
        return self._request(
            "POST",
            "invites",
            data={
                "invite": {
                    "invites_to_type": invites_to_type,
                    "invites_to_id": invites_to_id,
                    "invitee": invitee,
                    **fields,
                }
            },
        )


class RoleAction(BaseAction):
    def fetch_roles(self):
        """Fetch roles."""
        return self._request("GET", "roles")

    def fetch_role(self, role_id):
        """Fetch role."""
        return self._request("GET", f"roles/{self._id(role_id)}")


class RoleAssignmentAction(BaseAction):
    def fetch_role_assignments(
        self, ids=None, query=None, limit=None, offset=None, role_id=None,
        assignee_type=None, assignee_id=None, applies_to_type=None, applies_to_id=None,
        sort=None
    ):
        """Fetch role assignments."""
        return self._request(
            "GET",
            "role_assignments",
            params={
                "ids": ids,
                "query": query,
                "limit": limit,
                "offset": offset,
                "role_id": role_id,
                "assignee_type": assignee_type,
                "assignee_id": assignee_id,
                "applies_to_type": applies_to_type,
                "applies_to_id": applies_to_id,
                "sort": sort,
            },
        )

    def create_role_assignment(
        self, applies_to_type, applies_to_id, assignee_type, assignee_id, role_id, **fields
    ):
        """Create role assignment.

        Extra fields: user_id, organization_id, notify, place_id, group_id, valid_from,
        valid_until.
        """
        return self._request(
            "POST",
            "role_assignments",
            data={
                "role_assignment": {
                    "applies_to_type": applies_to_type,
                    "applies_to_id": applies_to_id,
                    "assignee_type": assignee_type,
                    "assignee_id": assignee_id,
                    "role_id": role_id,
                    **fields,
                }
            },
        )

    def fetch_role_assignment(self, role_assignment_id):
        """Fetch role assignment."""
        return self._request("GET", f"role_assignments/{self._id(role_assignment_id)}")

    def update_role_assignment(self, role_assignment_id, **fields):
        """Update role assignment.

        Fields: role_id, notify.
        """
        return self._request(
            "PATCH",
            f"role_assignments/{self._id(role_assignment_id)}",
            data={"role_assignment": {**fields}},
        )

    def delete_role_assignment(self, role_assignment_id):
        """Delete role assignment."""
        return self._request("DELETE", f"role_assignments/{self._id(role_assignment_id)}")


class TeamAction(BaseAction):
    def fetch_teams(self, ids=None, query=None, limit=None, offset=None, scope=None, sort=None):
        """Fetch teams."""
        return self._request(
            "GET",
            "teams",
            params={
                "ids": ids,
                "query": query,
                "limit": limit,
                "offset": offset,
                "scope": scope,
                "sort": sort,
            },
        )

    def create_team(self, name):
        """Create team."""
        return self._request("POST", "teams", data={"team": {"name": name}})

    def fetch_team(self, team_id):
        """Fetch team."""
        return self._request("GET", f"teams/{self._id(team_id)}")

    def update_team(self, team_id, **fields):
        """Update team.

        Fields: name.
        """
        return self._request("PATCH", f"teams/{self._id(team_id)}", data={"team": {**fields}})

    def delete_team(self, team_id):
        """Delete team."""
        return self._request("DELETE", f"teams/{self._id(team_id)}")


class TeamMembershipAction(BaseAction):
    def fetch_team_memberships(
        self, ids=None, member_type=None, member_id=None, team_id=None, limit=None,
        offset=None
    ):
        """Fetch team memberships."""
        return self._request(
            "GET",
            "team_memberships",
            params={
                "ids": ids,
                "member_type": member_type,
                "member_id": member_id,
                "team_id": team_id,
                "limit": limit,
                "offset": offset,
            },
        )

    def create_team_membership(self, team_id, member_id, member_type):
        """Create team membership."""
        return self._request(
            "POST",
            "team_memberships",
            data={
                "team_membership": {
                    "team_id": team_id,
                    "member_id": member_id,
                    "member_type": member_type,
                }
            },
        )

    def fetch_team_membership(self, team_membership_id):
        """Fetch team membership."""
        return self._request("GET", f"team_memberships/{self._id(team_membership_id)}")

    def delete_team_membership(self, team_membership_id):
        """Delete team membership."""
        return self._request("DELETE", f"team_memberships/{self._id(team_membership_id)}")


class ScheduleAction(BaseAction):
    def fetch_schedules(
        self, ids=None, limit=None, offset=None, consequence=None, scheduleable_type=None,
        scheduleable_id=None
    ):
        """Fetch schedules."""
        return self._request(
            "GET",
            "schedules",
            params={
                "ids": ids,
                "limit": limit,
                "offset": offset,
                "consequence": consequence,
                "scheduleable_type": scheduleable_type,
                "scheduleable_id": scheduleable_id,
            },
        )

    def create_schedule(self, enabled, consequence, scheduleable_type, scheduleable_id, **fields):
        """Create schedule.

        Extra fields: name, override, type, region, observed, ignored_holidays, monday,
        tuesday, wednesday, thursday, friday, saturday, sunday, starts_at_date,
        ends_at_date, starts_at, ends_at.
        """
        return self._request(
            "POST",
            "schedules",
            data={
                "schedule": {
                    "enabled": enabled,
                    "consequence": consequence,
                    "scheduleable_type": scheduleable_type,
                    "scheduleable_id": scheduleable_id,
                    **fields,
                }
            },
        )

    def fetch_schedule(self, schedule_id):
        """Fetch schedule."""
        return self._request("GET", f"schedules/{self._id(schedule_id)}")

    def update_schedule(self, schedule_id, **fields):
        """Update schedule.

        Fields: name, enabled, override, type, region, observed, ignored_holidays, monday,
        tuesday, wednesday, thursday, friday, saturday, sunday, starts_at_date,
        ends_at_date, starts_at, ends_at.
        """
        return self._request(
            "PATCH",
            f"schedules/{self._id(schedule_id)}",
            data={"schedule": {**fields}},
        )

    def delete_schedule(self, schedule_id):
        """Delete schedule."""
        return self._request("DELETE", f"schedules/{self._id(schedule_id)}")


class HolidayAction(BaseAction):
    def fetch_holiday_regions(self):
        """Fetch regions."""
        return self._request("GET", "holiday_calendars/regions")

    def fetch_holidays(self, region, year, observed):
        """Fetch holidays."""
        return self._request(
            "GET",
            f"holiday_calendars/{self._id(region)}/holidays",
            params={"year": year, "observed": observed},
        )


class PresenceAction(BaseAction):
    def fetch_presences(self, place_id, date, limit=None, offset=None):
        """Fetch presences."""
        return self._request(
            "GET",
            "presences",
            params={"limit": limit, "offset": offset, "place_id": place_id, "date": date},
        )


class ReportAction(BaseAction):
    def fetch_reports(self, ids=None, limit=None, offset=None):
        """Fetch reports."""
        return self._request(
            "GET",
            "reports",
            params={"ids": ids, "limit": limit, "offset": offset},
        )

    def create_report(self, name, reporter_id, **fields):
        """Create report.

        Extra fields: start_date, end_date, time_zone.
        """
        return self._request(
            "POST",
            "reports",
            data={"report": {"name": name, "reporter_id": reporter_id, **fields}},
        )

    def fetch_report(self, report_id):
        """Fetch report."""
        return self._request("GET", f"reports/{self._id(report_id)}")

    def delete_report(self, report_id):
        """Delete report."""
        return self._request("DELETE", f"reports/{self._id(report_id)}")

    def fetch_report_download_url(self, report_id):
        """Retrieves a download url for the report."""
        return self._request("POST", f"reports/{self._id(report_id)}/download")


class ScheduledReportAction(BaseAction):
    def fetch_scheduled_reports(self, ids=None, limit=None, offset=None):
        """Fetch scheduled reports."""
        return self._request(
            "GET",
            "scheduled_reports",
            params={"ids": ids, "limit": limit, "offset": offset},
        )

    def create_scheduled_report(
        self, name, reporter_id, period, frequency, scheduled_at, time_zone, **fields
    ):
        """Create scheduled report.

        Extra fields: emails, status.
        """
        return self._request(
            "POST",
            "scheduled_reports",
            data={
                "scheduled_report": {
                    "name": name,
                    "reporter_id": reporter_id,
                    "period": period,
                    "frequency": frequency,
                    "scheduled_at": scheduled_at,
                    "time_zone": time_zone,
                    **fields,
                }
            },
        )

    def fetch_scheduled_report(self, scheduled_report_id):
        """Fetch scheduled report."""
        return self._request("GET", f"scheduled_reports/{self._id(scheduled_report_id)}")

    def update_scheduled_report(self, scheduled_report_id, **fields):
        """Update scheduled report.

        Fields: name, status, period, frequency, scheduled_at, emails, time_zone.
        """
        return self._request(
            "PATCH",
            f"scheduled_reports/{self._id(scheduled_report_id)}",
            data={"scheduled_report": {**fields}},
        )

    def delete_scheduled_report(self, scheduled_report_id):
        """Delete scheduled report."""
        return self._request("DELETE", f"scheduled_reports/{self._id(scheduled_report_id)}")


class OrganizationAction(BaseAction):
    def fetch_organizations(self):
        """Fetch organizations."""
        return self._request("GET", "organizations")

    def fetch_public_organization(self, domain):
        """Fetch public organization."""
        return self._request("GET", f"organizations/{self._id(domain)}/public")

    def fetch_current_organization(self):
        """Fetch current organization."""
        return self._request("GET", "organization")

    def update_current_organization(self, **fields):
        """Update current organization.

        Fields: name, logo, address, description, device_logins_expire_after, time_zone,
        metadata, scim_enabled, web_authentication_api_enabled,
        identity_provider_issuer_url.
        """
        return self._request("PATCH", "organization", data={"organization": {**fields}})

    def fetch_organization_settings(self):
        """Fetch current organization settings."""
        return self._request("GET", "organization/settings")

    def fetch_organization_dashboard(self):
        """Fetch current organization dashboard."""
        return self._request("GET", "organization/dashboard")

    def fetch_subscription(self):
        """Fetch subscription."""
        return self._request("GET", "subscription")


class LoginAction(BaseAction):
    def fetch_logins(self, ids=None, user_id=None, limit=None, offset=None):
        """Fetch logins."""
        return self._request(
            "GET",
            "logins",
            params={"ids": ids, "user_id": user_id, "limit": limit, "offset": offset},
        )

    def delete_login(self, login_id):
        """Delete login."""
        return self._request("DELETE", f"logins/{self._id(login_id)}")

    def fetch_current_login(self, ids=None):
        """Fetch current login."""
        return self._request("GET", "login", params={"ids": ids})

    def update_current_login(self, **fields):
        """Update current login.

        Fields: name, push_token, ios_voip_push_token.
        """
        return self._request("PUT", "login", data={"login": {**fields}})

    def delete_current_login(self):
        """Delete current login."""
        return self._request("DELETE", "login")

    def delete_other_logins(self):
        """Delete any but the current login."""
        return self._request("DELETE", "login/elsewhere")


class IntegrationAction(BaseAction):
    def fetch_integrations(
        self, ids=None, query=None, place_id=None, scope=None, group_id=None, enabled=None,
        limit=None, offset=None
    ):
        """Fetch integrations."""
        return self._request(
            "GET",
            "integrations",
            params={
                "ids": ids,
                "query": query,
                "place_id": place_id,
                "scope": scope,
                "group_id": group_id,
                "enabled": enabled,
                "limit": limit,
                "offset": offset,
            },
        )

    def create_integration(self, name, type, **fields):
        """Create integration.

        Extra fields: enabled, active_directory_group_id, active_directory_tenant_id,
        active_directory_user_email_property, group_id, import_members_only, place_id,
        api_key, url, enabled_events, signature_key, jumpcloud_organization_id,
        jumpcloud_group_id.
        """
        return self._request(
            "POST",
            "integrations",
            data={"integration": {"name": name, "type": type, **fields}},
        )

    def fetch_integration(self, integration_id):
        """Fetch integration."""
        return self._request("GET", f"integrations/{self._id(integration_id)}")

    def update_integration(self, integration_id, **fields):
        """Update integration.

        Fields: name, enabled, active_directory_group_id, active_directory_tenant_id,
        active_directory_user_email_property, group_id, import_members_only, place_id,
        api_key, url, enabled_events, signature_key, jumpcloud_organization_id,
        jumpcloud_group_id.
        """
        return self._request(
            "PATCH",
            f"integrations/{self._id(integration_id)}",
            data={"integration": {**fields}},
        )

    def delete_integration(self, integration_id):
        """Delete integration."""
        return self._request("DELETE", f"integrations/{self._id(integration_id)}")


class CsvImportAction(BaseAction):
    def create_csv_user_import(self, file_name):
        """Create CsvUserImport."""
        return self._request(
            "POST",
            "csv_user_imports",
            data={"csv_user_import": {"file_name": file_name}},
        )

    def fetch_csv_user_import(self, csv_user_import_id):
        """Fetch CsvUserImport."""
        return self._request("GET", f"csv_user_imports/{self._id(csv_user_import_id)}")

    def create_csv_card_import(self, file_name):
        """Create CsvCardImport."""
        return self._request(
            "POST",
            "csv_card_imports",
            data={"csv_card_import": {"file_name": file_name}},
        )

    def fetch_csv_card_import(self, csv_card_import_id):
        """Fetch CsvCardImport."""
        return self._request("GET", f"csv_card_imports/{self._id(csv_card_import_id)}")

    def create_signed_upload_url(self, file_name, **fields):
        """Create signed upload URL.

        Extra fields: file_type.
        """
        return self._request(
            "POST",
            "signed_upload_urls",
            data={"signed_upload_url": {"file_name": file_name, **fields}},
        )


class ControllerWiringAction(BaseAction):
    def fetch_controller_inputs(self, controller_id):
        """Fetch controller inputs."""
        return self._request("GET", "controller_inputs", params={"controller_id": controller_id})

    def fetch_controller_input_connections(self, controller_id):
        """Fetch controller input connections."""
        return self._request(
            "GET",
            "controller_input_connections",
            params={"controller_id": controller_id},
        )

    def create_controller_input_connection(self, controller_input_id, type, **fields):
        """Create a controller input connection.

        Extra fields: enabled, duration, end_of_line_type, end_of_line_main_resistor,
        end_of_line_second_resistor, name, lock_id, action, zone_id.
        """
        return self._request(
            "POST",
            "controller_input_connections",
            data={
                "controller_input_connection": {
                    "controller_input_id": controller_input_id,
                    "type": type,
                    **fields,
                }
            },
        )

    def fetch_controller_input_connection(self, controller_input_connection_id):
        """Fetch a controller input connection."""
        return self._request(
            "GET",
            f"controller_input_connections/{self._id(controller_input_connection_id)}",
        )

    def update_controller_input_connection(self, controller_input_connection_id, **fields):
        """Update a controller input connection.

        Fields: enabled, duration, end_of_line_type, end_of_line_main_resistor,
        end_of_line_second_resistor, name, action.
        """
        return self._request(
            "PATCH",
            f"controller_input_connections/{self._id(controller_input_connection_id)}",
            data={"controller_input_connection": {**fields}},
        )

    def delete_controller_input_connection(self, controller_input_connection_id):
        """Delete a controller input connection."""
        return self._request(
            "DELETE",
            f"controller_input_connections/{self._id(controller_input_connection_id)}",
        )

    def fetch_controller_relays(self, controller_id):
        """Fetch controller relays."""
        return self._request("GET", "controller_relays", params={"controller_id": controller_id})

    def fetch_controller_relay_connections(self, controller_id):
        """Fetch controller relay connections."""
        return self._request(
            "GET",
            "controller_relay_connections",
            params={"controller_id": controller_id},
        )

    def create_controller_relay_connection(self, type, controller_relay_id, **fields):
        """Create a controller relay connection.

        Extra fields: lock_id, duration, name, elevator_stop_id, zone_id,
        duration_for_away_mode, duration_for_stay_mode.
        """
        return self._request(
            "POST",
            "controller_relay_connections",
            data={
                "controller_relay_connection": {
                    "type": type,
                    "controller_relay_id": controller_relay_id,
                    **fields,
                }
            },
        )

    def fetch_controller_relay_connection(self, controller_relay_connection_id):
        """Fetch a controller relay connection."""
        return self._request(
            "GET",
            f"controller_relay_connections/{self._id(controller_relay_connection_id)}",
        )

    def update_controller_relay_connection(self, controller_relay_connection_id, **fields):
        """Update a controller relay connection.

        Fields: duration, name, duration_for_away_mode, duration_for_stay_mode.
        """
        return self._request(
            "PATCH",
            f"controller_relay_connections/{self._id(controller_relay_connection_id)}",
            data={"controller_relay_connection": {**fields}},
        )

    def delete_controller_relay_connection(self, controller_relay_connection_id):
        """Delete a controller relay connection."""
        return self._request(
            "DELETE",
            f"controller_relay_connections/{self._id(controller_relay_connection_id)}",
        )

    def fetch_controller_wiegands(self, controller_id):
        """Fetch controller wiegands."""
        return self._request("GET", "controller_wiegands", params={"controller_id": controller_id})

    def fetch_controller_wiegand_connections(self, controller_id):
        """Fetch controller wiegand connections."""
        return self._request(
            "GET",
            "controller_wiegand_connections",
            params={"controller_id": controller_id},
        )

    def create_controller_wiegand_connection(self, type, controller_wiegand_id, **fields):
        """Create a controller wiegand connection.

        Extra fields: lock_id, elevator_id, name, virtual_card_format_name,
        virtual_card_card_number, virtual_card_facility_code, virtual_card_card_id,
        virtual_card_oem, virtual_card_uid, virtual_card_length, master_pin_code,
        facility_code, keypad_type.
        """
        return self._request(
            "POST",
            "controller_wiegand_connections",
            data={
                "controller_wiegand_connection": {
                    "type": type,
                    "controller_wiegand_id": controller_wiegand_id,
                    **fields,
                }
            },
        )

    def fetch_controller_wiegand_connection(self, controller_wiegand_connection_id):
        """Fetch a controller wiegand connection."""
        return self._request(
            "GET",
            f"controller_wiegand_connections/{self._id(controller_wiegand_connection_id)}",
        )

    def update_controller_wiegand_connection(self, controller_wiegand_connection_id, **fields):
        """Update a controller wiegand connection.

        Fields: name, virtual_card_format_name, virtual_card_card_number,
        virtual_card_facility_code, virtual_card_card_id, virtual_card_oem,
        virtual_card_uid, virtual_card_length.
        """
        return self._request(
            "PATCH",
            f"controller_wiegand_connections/{self._id(controller_wiegand_connection_id)}",
            data={"controller_wiegand_connection": {**fields}},
        )

    def delete_controller_wiegand_connection(self, controller_wiegand_connection_id):
        """Delete a controller wiegand connection."""
        return self._request(
            "DELETE",
            f"controller_wiegand_connections/{self._id(controller_wiegand_connection_id)}",
        )


RESOURCES = {
    "place": PlaceAction,
    "floor": FloorAction,
    "elevator": ElevatorAction,
    "elevator_stop": ElevatorStopAction,
    "camera_lock": CameraLockAction,
    "card_assignment": CardAssignmentAction,
    "controller": ControllerAction,
    "reader": ReaderAction,
    "terminal": TerminalAction,
    "wireless_lock": WirelessLockAction,
    "event": EventAction,
    "favorite": FavoriteAction,
    "group_link": GroupLinkAction,
    "group_lock": GroupLockAction,
    "group_elevator_stop": GroupElevatorStopAction,
    "group_terminal": GroupTerminalAction,
    "group_zone": GroupZoneAction,
    "guest": GuestAction,
    "invite": InviteAction,
    "role": RoleAction,
    "role_assignment": RoleAssignmentAction,
    "team": TeamAction,
    "team_membership": TeamMembershipAction,
    "schedule": ScheduleAction,
    "holiday": HolidayAction,
    "presence": PresenceAction,
    "report": ReportAction,
    "scheduled_report": ScheduledReportAction,
    "organization": OrganizationAction,
    "login": LoginAction,
    "integration": IntegrationAction,
    "csv_import": CsvImportAction,
    "controller_wiring": ControllerWiringAction,
}
