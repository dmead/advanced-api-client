from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetProfileHorizonResponse200Response")


@_attrs_define
class GetProfileHorizonResponse200Response:
    """
    Attributes:
        altitudes (list[float] | Unset):
        azimuths (list[float] | Unset):
    """

    altitudes: list[float] | Unset = UNSET
    azimuths: list[float] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        altitudes: list[float] | Unset = UNSET
        if not isinstance(self.altitudes, Unset):
            altitudes = self.altitudes

        azimuths: list[float] | Unset = UNSET
        if not isinstance(self.azimuths, Unset):
            azimuths = self.azimuths

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if altitudes is not UNSET:
            field_dict["Altitudes"] = altitudes
        if azimuths is not UNSET:
            field_dict["Azimuths"] = azimuths

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        altitudes = cast(list[float], d.pop("Altitudes", UNSET))

        azimuths = cast(list[float], d.pop("Azimuths", UNSET))

        get_profile_horizon_response_200_response = cls(
            altitudes=altitudes,
            azimuths=azimuths,
        )

        get_profile_horizon_response_200_response.additional_properties = d
        return get_profile_horizon_response_200_response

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
