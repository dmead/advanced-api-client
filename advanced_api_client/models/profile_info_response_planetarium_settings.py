from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.profile_info_response_planetarium_settings_preferred_planetarium import (
    ProfileInfoResponsePlanetariumSettingsPreferredPlanetarium,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ProfileInfoResponsePlanetariumSettings")


@_attrs_define
class ProfileInfoResponsePlanetariumSettings:
    """
    Attributes:
        stellarium_host (str | Unset):
        stellarium_port (int | Unset):
        cd_c_host (str | Unset):
        cd_c_port (int | Unset):
        tsx_host (str | Unset):
        tsx_port (int | Unset):
        tsx_use_selected_object (bool | Unset):
        hnsky_host (str | Unset):
        hnsky_port (int | Unset):
        c2a_host (str | Unset):
        c2a_port (int | Unset):
        skytech_x_host (str | Unset):
        skytech_x_port (int | Unset):
        preferred_planetarium (ProfileInfoResponsePlanetariumSettingsPreferredPlanetarium | Unset):
    """

    stellarium_host: str | Unset = UNSET
    stellarium_port: int | Unset = UNSET
    cd_c_host: str | Unset = UNSET
    cd_c_port: int | Unset = UNSET
    tsx_host: str | Unset = UNSET
    tsx_port: int | Unset = UNSET
    tsx_use_selected_object: bool | Unset = UNSET
    hnsky_host: str | Unset = UNSET
    hnsky_port: int | Unset = UNSET
    c2a_host: str | Unset = UNSET
    c2a_port: int | Unset = UNSET
    skytech_x_host: str | Unset = UNSET
    skytech_x_port: int | Unset = UNSET
    preferred_planetarium: ProfileInfoResponsePlanetariumSettingsPreferredPlanetarium | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        stellarium_host = self.stellarium_host

        stellarium_port = self.stellarium_port

        cd_c_host = self.cd_c_host

        cd_c_port = self.cd_c_port

        tsx_host = self.tsx_host

        tsx_port = self.tsx_port

        tsx_use_selected_object = self.tsx_use_selected_object

        hnsky_host = self.hnsky_host

        hnsky_port = self.hnsky_port

        c2a_host = self.c2a_host

        c2a_port = self.c2a_port

        skytech_x_host = self.skytech_x_host

        skytech_x_port = self.skytech_x_port

        preferred_planetarium: str | Unset = UNSET
        if not isinstance(self.preferred_planetarium, Unset):
            preferred_planetarium = self.preferred_planetarium.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if stellarium_host is not UNSET:
            field_dict["StellariumHost"] = stellarium_host
        if stellarium_port is not UNSET:
            field_dict["StellariumPort"] = stellarium_port
        if cd_c_host is not UNSET:
            field_dict["CdCHost"] = cd_c_host
        if cd_c_port is not UNSET:
            field_dict["CdCPort"] = cd_c_port
        if tsx_host is not UNSET:
            field_dict["TSXHost"] = tsx_host
        if tsx_port is not UNSET:
            field_dict["TSXPort"] = tsx_port
        if tsx_use_selected_object is not UNSET:
            field_dict["TSXUseSelectedObject"] = tsx_use_selected_object
        if hnsky_host is not UNSET:
            field_dict["HNSKYHost"] = hnsky_host
        if hnsky_port is not UNSET:
            field_dict["HNSKYPort"] = hnsky_port
        if c2a_host is not UNSET:
            field_dict["C2AHost"] = c2a_host
        if c2a_port is not UNSET:
            field_dict["C2APort"] = c2a_port
        if skytech_x_host is not UNSET:
            field_dict["SkytechXHost"] = skytech_x_host
        if skytech_x_port is not UNSET:
            field_dict["SkytechXPort"] = skytech_x_port
        if preferred_planetarium is not UNSET:
            field_dict["PreferredPlanetarium"] = preferred_planetarium

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        stellarium_host = d.pop("StellariumHost", UNSET)

        stellarium_port = d.pop("StellariumPort", UNSET)

        cd_c_host = d.pop("CdCHost", UNSET)

        cd_c_port = d.pop("CdCPort", UNSET)

        tsx_host = d.pop("TSXHost", UNSET)

        tsx_port = d.pop("TSXPort", UNSET)

        tsx_use_selected_object = d.pop("TSXUseSelectedObject", UNSET)

        hnsky_host = d.pop("HNSKYHost", UNSET)

        hnsky_port = d.pop("HNSKYPort", UNSET)

        c2a_host = d.pop("C2AHost", UNSET)

        c2a_port = d.pop("C2APort", UNSET)

        skytech_x_host = d.pop("SkytechXHost", UNSET)

        skytech_x_port = d.pop("SkytechXPort", UNSET)

        _preferred_planetarium = d.pop("PreferredPlanetarium", UNSET)
        preferred_planetarium: ProfileInfoResponsePlanetariumSettingsPreferredPlanetarium | Unset
        if isinstance(_preferred_planetarium, Unset):
            preferred_planetarium = UNSET
        else:
            preferred_planetarium = ProfileInfoResponsePlanetariumSettingsPreferredPlanetarium(_preferred_planetarium)

        profile_info_response_planetarium_settings = cls(
            stellarium_host=stellarium_host,
            stellarium_port=stellarium_port,
            cd_c_host=cd_c_host,
            cd_c_port=cd_c_port,
            tsx_host=tsx_host,
            tsx_port=tsx_port,
            tsx_use_selected_object=tsx_use_selected_object,
            hnsky_host=hnsky_host,
            hnsky_port=hnsky_port,
            c2a_host=c2a_host,
            c2a_port=c2a_port,
            skytech_x_host=skytech_x_host,
            skytech_x_port=skytech_x_port,
            preferred_planetarium=preferred_planetarium,
        )

        profile_info_response_planetarium_settings.additional_properties = d
        return profile_info_response_planetarium_settings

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
