from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.profile_info_response_image_file_settings_file_type import ProfileInfoResponseImageFileSettingsFileType
from ..models.profile_info_response_image_file_settings_fits_compression_type import (
    ProfileInfoResponseImageFileSettingsFITSCompressionType,
)
from ..models.profile_info_response_image_file_settings_tiff_compression_type import (
    ProfileInfoResponseImageFileSettingsTIFFCompressionType,
)
from ..models.profile_info_response_image_file_settings_xisf_checksum_type import (
    ProfileInfoResponseImageFileSettingsXISFChecksumType,
)
from ..models.profile_info_response_image_file_settings_xisf_compression_type import (
    ProfileInfoResponseImageFileSettingsXISFCompressionType,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ProfileInfoResponseImageFileSettings")


@_attrs_define
class ProfileInfoResponseImageFileSettings:
    """
    Attributes:
        file_path (str | Unset):
        file_pattern (str | Unset):
        file_pattern_dark (str | Unset):
        file_pattern_bias (str | Unset):
        file_pattern_flat (str | Unset):
        file_type (ProfileInfoResponseImageFileSettingsFileType | Unset):
        tiff_compression_type (ProfileInfoResponseImageFileSettingsTIFFCompressionType | Unset):
        xisf_compression_type (ProfileInfoResponseImageFileSettingsXISFCompressionType | Unset):
        xisf_checksum_type (ProfileInfoResponseImageFileSettingsXISFChecksumType | Unset):
        xisf_byte_shuffling (bool | Unset):
        fits_compression_type (ProfileInfoResponseImageFileSettingsFITSCompressionType | Unset):
        fits_add_fz_extension (bool | Unset):
        fits_use_legacy_writer (bool | Unset):
    """

    file_path: str | Unset = UNSET
    file_pattern: str | Unset = UNSET
    file_pattern_dark: str | Unset = UNSET
    file_pattern_bias: str | Unset = UNSET
    file_pattern_flat: str | Unset = UNSET
    file_type: ProfileInfoResponseImageFileSettingsFileType | Unset = UNSET
    tiff_compression_type: ProfileInfoResponseImageFileSettingsTIFFCompressionType | Unset = UNSET
    xisf_compression_type: ProfileInfoResponseImageFileSettingsXISFCompressionType | Unset = UNSET
    xisf_checksum_type: ProfileInfoResponseImageFileSettingsXISFChecksumType | Unset = UNSET
    xisf_byte_shuffling: bool | Unset = UNSET
    fits_compression_type: ProfileInfoResponseImageFileSettingsFITSCompressionType | Unset = UNSET
    fits_add_fz_extension: bool | Unset = UNSET
    fits_use_legacy_writer: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        file_path = self.file_path

        file_pattern = self.file_pattern

        file_pattern_dark = self.file_pattern_dark

        file_pattern_bias = self.file_pattern_bias

        file_pattern_flat = self.file_pattern_flat

        file_type: str | Unset = UNSET
        if not isinstance(self.file_type, Unset):
            file_type = self.file_type.value

        tiff_compression_type: str | Unset = UNSET
        if not isinstance(self.tiff_compression_type, Unset):
            tiff_compression_type = self.tiff_compression_type.value

        xisf_compression_type: str | Unset = UNSET
        if not isinstance(self.xisf_compression_type, Unset):
            xisf_compression_type = self.xisf_compression_type.value

        xisf_checksum_type: str | Unset = UNSET
        if not isinstance(self.xisf_checksum_type, Unset):
            xisf_checksum_type = self.xisf_checksum_type.value

        xisf_byte_shuffling = self.xisf_byte_shuffling

        fits_compression_type: str | Unset = UNSET
        if not isinstance(self.fits_compression_type, Unset):
            fits_compression_type = self.fits_compression_type.value

        fits_add_fz_extension = self.fits_add_fz_extension

        fits_use_legacy_writer = self.fits_use_legacy_writer

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if file_path is not UNSET:
            field_dict["FilePath"] = file_path
        if file_pattern is not UNSET:
            field_dict["FilePattern"] = file_pattern
        if file_pattern_dark is not UNSET:
            field_dict["FilePatternDARK"] = file_pattern_dark
        if file_pattern_bias is not UNSET:
            field_dict["FilePatternBIAS"] = file_pattern_bias
        if file_pattern_flat is not UNSET:
            field_dict["FilePatternFLAT"] = file_pattern_flat
        if file_type is not UNSET:
            field_dict["FileType"] = file_type
        if tiff_compression_type is not UNSET:
            field_dict["TIFFCompressionType"] = tiff_compression_type
        if xisf_compression_type is not UNSET:
            field_dict["XISFCompressionType"] = xisf_compression_type
        if xisf_checksum_type is not UNSET:
            field_dict["XISFChecksumType"] = xisf_checksum_type
        if xisf_byte_shuffling is not UNSET:
            field_dict["XISFByteShuffling"] = xisf_byte_shuffling
        if fits_compression_type is not UNSET:
            field_dict["FITSCompressionType"] = fits_compression_type
        if fits_add_fz_extension is not UNSET:
            field_dict["FITSAddFzExtension"] = fits_add_fz_extension
        if fits_use_legacy_writer is not UNSET:
            field_dict["FITSUseLegacyWriter"] = fits_use_legacy_writer

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        file_path = d.pop("FilePath", UNSET)

        file_pattern = d.pop("FilePattern", UNSET)

        file_pattern_dark = d.pop("FilePatternDARK", UNSET)

        file_pattern_bias = d.pop("FilePatternBIAS", UNSET)

        file_pattern_flat = d.pop("FilePatternFLAT", UNSET)

        _file_type = d.pop("FileType", UNSET)
        file_type: ProfileInfoResponseImageFileSettingsFileType | Unset
        if isinstance(_file_type, Unset):
            file_type = UNSET
        else:
            file_type = ProfileInfoResponseImageFileSettingsFileType(_file_type)

        _tiff_compression_type = d.pop("TIFFCompressionType", UNSET)
        tiff_compression_type: ProfileInfoResponseImageFileSettingsTIFFCompressionType | Unset
        if isinstance(_tiff_compression_type, Unset):
            tiff_compression_type = UNSET
        else:
            tiff_compression_type = ProfileInfoResponseImageFileSettingsTIFFCompressionType(_tiff_compression_type)

        _xisf_compression_type = d.pop("XISFCompressionType", UNSET)
        xisf_compression_type: ProfileInfoResponseImageFileSettingsXISFCompressionType | Unset
        if isinstance(_xisf_compression_type, Unset):
            xisf_compression_type = UNSET
        else:
            xisf_compression_type = ProfileInfoResponseImageFileSettingsXISFCompressionType(_xisf_compression_type)

        _xisf_checksum_type = d.pop("XISFChecksumType", UNSET)
        xisf_checksum_type: ProfileInfoResponseImageFileSettingsXISFChecksumType | Unset
        if isinstance(_xisf_checksum_type, Unset):
            xisf_checksum_type = UNSET
        else:
            xisf_checksum_type = ProfileInfoResponseImageFileSettingsXISFChecksumType(_xisf_checksum_type)

        xisf_byte_shuffling = d.pop("XISFByteShuffling", UNSET)

        _fits_compression_type = d.pop("FITSCompressionType", UNSET)
        fits_compression_type: ProfileInfoResponseImageFileSettingsFITSCompressionType | Unset
        if isinstance(_fits_compression_type, Unset):
            fits_compression_type = UNSET
        else:
            fits_compression_type = ProfileInfoResponseImageFileSettingsFITSCompressionType(_fits_compression_type)

        fits_add_fz_extension = d.pop("FITSAddFzExtension", UNSET)

        fits_use_legacy_writer = d.pop("FITSUseLegacyWriter", UNSET)

        profile_info_response_image_file_settings = cls(
            file_path=file_path,
            file_pattern=file_pattern,
            file_pattern_dark=file_pattern_dark,
            file_pattern_bias=file_pattern_bias,
            file_pattern_flat=file_pattern_flat,
            file_type=file_type,
            tiff_compression_type=tiff_compression_type,
            xisf_compression_type=xisf_compression_type,
            xisf_checksum_type=xisf_checksum_type,
            xisf_byte_shuffling=xisf_byte_shuffling,
            fits_compression_type=fits_compression_type,
            fits_add_fz_extension=fits_add_fz_extension,
            fits_use_legacy_writer=fits_use_legacy_writer,
        )

        profile_info_response_image_file_settings.additional_properties = d
        return profile_info_response_image_file_settings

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
