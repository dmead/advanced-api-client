from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_livestack_image_available_response_200_response_item import (
        GetLivestackImageAvailableResponse200ResponseItem,
    )


T = TypeVar("T", bound="GetLivestackImageAvailableResponse200")


@_attrs_define
class GetLivestackImageAvailableResponse200:
    """
    Attributes:
        response (list[GetLivestackImageAvailableResponse200ResponseItem] | Unset):
        error (str | Unset):
        status_code (int | Unset):  Example: 200.
        success (bool | Unset):  Example: True.
        type_ (str | Unset):  Example: API.
    """

    response: list[GetLivestackImageAvailableResponse200ResponseItem] | Unset = UNSET
    error: str | Unset = UNSET
    status_code: int | Unset = UNSET
    success: bool | Unset = UNSET
    type_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        response: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.response, Unset):
            response = []
            for response_item_data in self.response:
                response_item = response_item_data.to_dict()
                response.append(response_item)

        error = self.error

        status_code = self.status_code

        success = self.success

        type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if response is not UNSET:
            field_dict["Response"] = response
        if error is not UNSET:
            field_dict["Error"] = error
        if status_code is not UNSET:
            field_dict["StatusCode"] = status_code
        if success is not UNSET:
            field_dict["Success"] = success
        if type_ is not UNSET:
            field_dict["Type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_livestack_image_available_response_200_response_item import (
            GetLivestackImageAvailableResponse200ResponseItem,
        )

        d = dict(src_dict)
        response = []
        _response = d.pop("Response", UNSET)
        for response_item_data in _response or []:
            response_item = GetLivestackImageAvailableResponse200ResponseItem.from_dict(response_item_data)

            response.append(response_item)

        error = d.pop("Error", UNSET)

        status_code = d.pop("StatusCode", UNSET)

        success = d.pop("Success", UNSET)

        type_ = d.pop("Type", UNSET)

        get_livestack_image_available_response_200 = cls(
            response=response,
            error=error,
            status_code=status_code,
            success=success,
            type_=type_,
        )

        get_livestack_image_available_response_200.additional_properties = d
        return get_livestack_image_available_response_200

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
