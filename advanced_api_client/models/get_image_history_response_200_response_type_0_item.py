from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_image_history_response_200_response_type_0_item_image_type import (
    GetImageHistoryResponse200ResponseType0ItemImageType,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="GetImageHistoryResponse200ResponseType0Item")


@_attrs_define
class GetImageHistoryResponse200ResponseType0Item:
    """
    Attributes:
        exposure_time (float | Unset):
        image_type (GetImageHistoryResponse200ResponseType0ItemImageType | Unset):
        filter_ (str | Unset):
        rms_text (str | Unset):
        temperature (str | Unset):
        camera_name (str | Unset):
        gain (int | Unset):
        offset (int | Unset):
        date (str | Unset):
        telescope_name (str | Unset):
        focal_length (float | Unset):
        st_dev (float | Unset):
        mean (float | Unset):
        median (float | Unset):
        stars (int | Unset):
        hfr (float | Unset):
        is_bayered (bool | Unset):
    """

    exposure_time: float | Unset = UNSET
    image_type: GetImageHistoryResponse200ResponseType0ItemImageType | Unset = UNSET
    filter_: str | Unset = UNSET
    rms_text: str | Unset = UNSET
    temperature: str | Unset = UNSET
    camera_name: str | Unset = UNSET
    gain: int | Unset = UNSET
    offset: int | Unset = UNSET
    date: str | Unset = UNSET
    telescope_name: str | Unset = UNSET
    focal_length: float | Unset = UNSET
    st_dev: float | Unset = UNSET
    mean: float | Unset = UNSET
    median: float | Unset = UNSET
    stars: int | Unset = UNSET
    hfr: float | Unset = UNSET
    is_bayered: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        exposure_time = self.exposure_time

        image_type: str | Unset = UNSET
        if not isinstance(self.image_type, Unset):
            image_type = self.image_type.value

        filter_ = self.filter_

        rms_text = self.rms_text

        temperature = self.temperature

        camera_name = self.camera_name

        gain = self.gain

        offset = self.offset

        date = self.date

        telescope_name = self.telescope_name

        focal_length = self.focal_length

        st_dev = self.st_dev

        mean = self.mean

        median = self.median

        stars = self.stars

        hfr = self.hfr

        is_bayered = self.is_bayered

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if exposure_time is not UNSET:
            field_dict["ExposureTime"] = exposure_time
        if image_type is not UNSET:
            field_dict["ImageType"] = image_type
        if filter_ is not UNSET:
            field_dict["Filter"] = filter_
        if rms_text is not UNSET:
            field_dict["RmsText"] = rms_text
        if temperature is not UNSET:
            field_dict["Temperature"] = temperature
        if camera_name is not UNSET:
            field_dict["CameraName"] = camera_name
        if gain is not UNSET:
            field_dict["Gain"] = gain
        if offset is not UNSET:
            field_dict["Offset"] = offset
        if date is not UNSET:
            field_dict["Date"] = date
        if telescope_name is not UNSET:
            field_dict["TelescopeName"] = telescope_name
        if focal_length is not UNSET:
            field_dict["FocalLength"] = focal_length
        if st_dev is not UNSET:
            field_dict["StDev"] = st_dev
        if mean is not UNSET:
            field_dict["Mean"] = mean
        if median is not UNSET:
            field_dict["Median"] = median
        if stars is not UNSET:
            field_dict["Stars"] = stars
        if hfr is not UNSET:
            field_dict["HFR"] = hfr
        if is_bayered is not UNSET:
            field_dict["IsBayered"] = is_bayered

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        exposure_time = d.pop("ExposureTime", UNSET)

        _image_type = d.pop("ImageType", UNSET)
        image_type: GetImageHistoryResponse200ResponseType0ItemImageType | Unset
        if isinstance(_image_type, Unset):
            image_type = UNSET
        else:
            image_type = GetImageHistoryResponse200ResponseType0ItemImageType(_image_type)

        filter_ = d.pop("Filter", UNSET)

        rms_text = d.pop("RmsText", UNSET)

        temperature = d.pop("Temperature", UNSET)

        camera_name = d.pop("CameraName", UNSET)

        gain = d.pop("Gain", UNSET)

        offset = d.pop("Offset", UNSET)

        date = d.pop("Date", UNSET)

        telescope_name = d.pop("TelescopeName", UNSET)

        focal_length = d.pop("FocalLength", UNSET)

        st_dev = d.pop("StDev", UNSET)

        mean = d.pop("Mean", UNSET)

        median = d.pop("Median", UNSET)

        stars = d.pop("Stars", UNSET)

        hfr = d.pop("HFR", UNSET)

        is_bayered = d.pop("IsBayered", UNSET)

        get_image_history_response_200_response_type_0_item = cls(
            exposure_time=exposure_time,
            image_type=image_type,
            filter_=filter_,
            rms_text=rms_text,
            temperature=temperature,
            camera_name=camera_name,
            gain=gain,
            offset=offset,
            date=date,
            telescope_name=telescope_name,
            focal_length=focal_length,
            st_dev=st_dev,
            mean=mean,
            median=median,
            stars=stars,
            hfr=hfr,
            is_bayered=is_bayered,
        )

        get_image_history_response_200_response_type_0_item.additional_properties = d
        return get_image_history_response_200_response_type_0_item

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
