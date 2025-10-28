from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dome_info_response_shutter_status import DomeInfoResponseShutterStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="DomeInfoResponse")


@_attrs_define
class DomeInfoResponse:
    """
    Attributes:
        shutter_status (DomeInfoResponseShutterStatus | Unset):
        driver_can_follow (bool | Unset):
        can_set_shutter (bool | Unset):
        can_set_park (bool | Unset):
        can_set_azimuth (bool | Unset):
        can_sync_azimuth (bool | Unset):
        can_park (bool | Unset):
        can_find_home (bool | Unset):
        at_park (bool | Unset):
        at_home (bool | Unset):
        driver_following (bool | Unset):
        slewing (bool | Unset):
        azimuth (int | Unset):
        supported_actions (list[Any] | Unset):
        connected (bool | Unset):
        name (str | Unset):
        display_name (str | Unset):
        description (str | Unset):
        driver_info (str | Unset):
        driver_version (str | Unset):
        device_id (str | Unset):
        is_following (bool | Unset):
        is_synchronized (bool | Unset):
    """

    shutter_status: DomeInfoResponseShutterStatus | Unset = UNSET
    driver_can_follow: bool | Unset = UNSET
    can_set_shutter: bool | Unset = UNSET
    can_set_park: bool | Unset = UNSET
    can_set_azimuth: bool | Unset = UNSET
    can_sync_azimuth: bool | Unset = UNSET
    can_park: bool | Unset = UNSET
    can_find_home: bool | Unset = UNSET
    at_park: bool | Unset = UNSET
    at_home: bool | Unset = UNSET
    driver_following: bool | Unset = UNSET
    slewing: bool | Unset = UNSET
    azimuth: int | Unset = UNSET
    supported_actions: list[Any] | Unset = UNSET
    connected: bool | Unset = UNSET
    name: str | Unset = UNSET
    display_name: str | Unset = UNSET
    description: str | Unset = UNSET
    driver_info: str | Unset = UNSET
    driver_version: str | Unset = UNSET
    device_id: str | Unset = UNSET
    is_following: bool | Unset = UNSET
    is_synchronized: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        shutter_status: str | Unset = UNSET
        if not isinstance(self.shutter_status, Unset):
            shutter_status = self.shutter_status.value

        driver_can_follow = self.driver_can_follow

        can_set_shutter = self.can_set_shutter

        can_set_park = self.can_set_park

        can_set_azimuth = self.can_set_azimuth

        can_sync_azimuth = self.can_sync_azimuth

        can_park = self.can_park

        can_find_home = self.can_find_home

        at_park = self.at_park

        at_home = self.at_home

        driver_following = self.driver_following

        slewing = self.slewing

        azimuth = self.azimuth

        supported_actions: list[Any] | Unset = UNSET
        if not isinstance(self.supported_actions, Unset):
            supported_actions = self.supported_actions

        connected = self.connected

        name = self.name

        display_name = self.display_name

        description = self.description

        driver_info = self.driver_info

        driver_version = self.driver_version

        device_id = self.device_id

        is_following = self.is_following

        is_synchronized = self.is_synchronized

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if shutter_status is not UNSET:
            field_dict["ShutterStatus"] = shutter_status
        if driver_can_follow is not UNSET:
            field_dict["DriverCanFollow"] = driver_can_follow
        if can_set_shutter is not UNSET:
            field_dict["CanSetShutter"] = can_set_shutter
        if can_set_park is not UNSET:
            field_dict["CanSetPark"] = can_set_park
        if can_set_azimuth is not UNSET:
            field_dict["CanSetAzimuth"] = can_set_azimuth
        if can_sync_azimuth is not UNSET:
            field_dict["CanSyncAzimuth"] = can_sync_azimuth
        if can_park is not UNSET:
            field_dict["CanPark"] = can_park
        if can_find_home is not UNSET:
            field_dict["CanFindHome"] = can_find_home
        if at_park is not UNSET:
            field_dict["AtPark"] = at_park
        if at_home is not UNSET:
            field_dict["AtHome"] = at_home
        if driver_following is not UNSET:
            field_dict["DriverFollowing"] = driver_following
        if slewing is not UNSET:
            field_dict["Slewing"] = slewing
        if azimuth is not UNSET:
            field_dict["Azimuth"] = azimuth
        if supported_actions is not UNSET:
            field_dict["SupportedActions"] = supported_actions
        if connected is not UNSET:
            field_dict["Connected"] = connected
        if name is not UNSET:
            field_dict["Name"] = name
        if display_name is not UNSET:
            field_dict["DisplayName"] = display_name
        if description is not UNSET:
            field_dict["Description"] = description
        if driver_info is not UNSET:
            field_dict["DriverInfo"] = driver_info
        if driver_version is not UNSET:
            field_dict["DriverVersion"] = driver_version
        if device_id is not UNSET:
            field_dict["DeviceId"] = device_id
        if is_following is not UNSET:
            field_dict["IsFollowing"] = is_following
        if is_synchronized is not UNSET:
            field_dict["IsSynchronized"] = is_synchronized

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _shutter_status = d.pop("ShutterStatus", UNSET)
        shutter_status: DomeInfoResponseShutterStatus | Unset
        if isinstance(_shutter_status, Unset):
            shutter_status = UNSET
        else:
            shutter_status = DomeInfoResponseShutterStatus(_shutter_status)

        driver_can_follow = d.pop("DriverCanFollow", UNSET)

        can_set_shutter = d.pop("CanSetShutter", UNSET)

        can_set_park = d.pop("CanSetPark", UNSET)

        can_set_azimuth = d.pop("CanSetAzimuth", UNSET)

        can_sync_azimuth = d.pop("CanSyncAzimuth", UNSET)

        can_park = d.pop("CanPark", UNSET)

        can_find_home = d.pop("CanFindHome", UNSET)

        at_park = d.pop("AtPark", UNSET)

        at_home = d.pop("AtHome", UNSET)

        driver_following = d.pop("DriverFollowing", UNSET)

        slewing = d.pop("Slewing", UNSET)

        azimuth = d.pop("Azimuth", UNSET)

        supported_actions = cast(list[Any], d.pop("SupportedActions", UNSET))

        connected = d.pop("Connected", UNSET)

        name = d.pop("Name", UNSET)

        display_name = d.pop("DisplayName", UNSET)

        description = d.pop("Description", UNSET)

        driver_info = d.pop("DriverInfo", UNSET)

        driver_version = d.pop("DriverVersion", UNSET)

        device_id = d.pop("DeviceId", UNSET)

        is_following = d.pop("IsFollowing", UNSET)

        is_synchronized = d.pop("IsSynchronized", UNSET)

        dome_info_response = cls(
            shutter_status=shutter_status,
            driver_can_follow=driver_can_follow,
            can_set_shutter=can_set_shutter,
            can_set_park=can_set_park,
            can_set_azimuth=can_set_azimuth,
            can_sync_azimuth=can_sync_azimuth,
            can_park=can_park,
            can_find_home=can_find_home,
            at_park=at_park,
            at_home=at_home,
            driver_following=driver_following,
            slewing=slewing,
            azimuth=azimuth,
            supported_actions=supported_actions,
            connected=connected,
            name=name,
            display_name=display_name,
            description=description,
            driver_info=driver_info,
            driver_version=driver_version,
            device_id=device_id,
            is_following=is_following,
            is_synchronized=is_synchronized,
        )

        dome_info_response.additional_properties = d
        return dome_info_response

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
