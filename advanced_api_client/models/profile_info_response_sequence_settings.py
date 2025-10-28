from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProfileInfoResponseSequenceSettings")


@_attrs_define
class ProfileInfoResponseSequenceSettings:
    """
    Attributes:
        estimated_download_time (str | Unset):
        template_path (str | Unset):
        time_span_in_ticks (int | Unset):
        park_mount_at_sequence_end (bool | Unset):
        close_dome_shutter_at_sequence_end (bool | Unset):
        park_dome_at_sequence_end (bool | Unset):
        warm_cam_at_sequence_end (bool | Unset):
        default_sequence_folder (str | Unset):
        startup_sequence_template (str | Unset):
        sequencer_templates_folder (str | Unset):
        sequencer_targets_folder (str | Unset):
        collapse_sequencer_templates_by_default (bool | Unset):
        cool_camera_at_sequence_start (bool | Unset):
        unpar_mount_at_sequence_start (bool | Unset):
        open_dome_shutter_at_sequence_start (bool | Unset):
        do_meridian_flip (bool | Unset):
        disable_simple_sequencer (bool | Unset):
    """

    estimated_download_time: str | Unset = UNSET
    template_path: str | Unset = UNSET
    time_span_in_ticks: int | Unset = UNSET
    park_mount_at_sequence_end: bool | Unset = UNSET
    close_dome_shutter_at_sequence_end: bool | Unset = UNSET
    park_dome_at_sequence_end: bool | Unset = UNSET
    warm_cam_at_sequence_end: bool | Unset = UNSET
    default_sequence_folder: str | Unset = UNSET
    startup_sequence_template: str | Unset = UNSET
    sequencer_templates_folder: str | Unset = UNSET
    sequencer_targets_folder: str | Unset = UNSET
    collapse_sequencer_templates_by_default: bool | Unset = UNSET
    cool_camera_at_sequence_start: bool | Unset = UNSET
    unpar_mount_at_sequence_start: bool | Unset = UNSET
    open_dome_shutter_at_sequence_start: bool | Unset = UNSET
    do_meridian_flip: bool | Unset = UNSET
    disable_simple_sequencer: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        estimated_download_time = self.estimated_download_time

        template_path = self.template_path

        time_span_in_ticks = self.time_span_in_ticks

        park_mount_at_sequence_end = self.park_mount_at_sequence_end

        close_dome_shutter_at_sequence_end = self.close_dome_shutter_at_sequence_end

        park_dome_at_sequence_end = self.park_dome_at_sequence_end

        warm_cam_at_sequence_end = self.warm_cam_at_sequence_end

        default_sequence_folder = self.default_sequence_folder

        startup_sequence_template = self.startup_sequence_template

        sequencer_templates_folder = self.sequencer_templates_folder

        sequencer_targets_folder = self.sequencer_targets_folder

        collapse_sequencer_templates_by_default = self.collapse_sequencer_templates_by_default

        cool_camera_at_sequence_start = self.cool_camera_at_sequence_start

        unpar_mount_at_sequence_start = self.unpar_mount_at_sequence_start

        open_dome_shutter_at_sequence_start = self.open_dome_shutter_at_sequence_start

        do_meridian_flip = self.do_meridian_flip

        disable_simple_sequencer = self.disable_simple_sequencer

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if estimated_download_time is not UNSET:
            field_dict["EstimatedDownloadTime"] = estimated_download_time
        if template_path is not UNSET:
            field_dict["TemplatePath"] = template_path
        if time_span_in_ticks is not UNSET:
            field_dict["TimeSpanInTicks"] = time_span_in_ticks
        if park_mount_at_sequence_end is not UNSET:
            field_dict["ParkMountAtSequenceEnd"] = park_mount_at_sequence_end
        if close_dome_shutter_at_sequence_end is not UNSET:
            field_dict["CloseDomeShutterAtSequenceEnd"] = close_dome_shutter_at_sequence_end
        if park_dome_at_sequence_end is not UNSET:
            field_dict["ParkDomeAtSequenceEnd"] = park_dome_at_sequence_end
        if warm_cam_at_sequence_end is not UNSET:
            field_dict["WarmCamAtSequenceEnd"] = warm_cam_at_sequence_end
        if default_sequence_folder is not UNSET:
            field_dict["DefaultSequenceFolder"] = default_sequence_folder
        if startup_sequence_template is not UNSET:
            field_dict["StartupSequenceTemplate"] = startup_sequence_template
        if sequencer_templates_folder is not UNSET:
            field_dict["SequencerTemplatesFolder"] = sequencer_templates_folder
        if sequencer_targets_folder is not UNSET:
            field_dict["SequencerTargetsFolder"] = sequencer_targets_folder
        if collapse_sequencer_templates_by_default is not UNSET:
            field_dict["CollapseSequencerTemplatesByDefault"] = collapse_sequencer_templates_by_default
        if cool_camera_at_sequence_start is not UNSET:
            field_dict["CoolCameraAtSequenceStart"] = cool_camera_at_sequence_start
        if unpar_mount_at_sequence_start is not UNSET:
            field_dict["UnparMountAtSequenceStart"] = unpar_mount_at_sequence_start
        if open_dome_shutter_at_sequence_start is not UNSET:
            field_dict["OpenDomeShutterAtSequenceStart"] = open_dome_shutter_at_sequence_start
        if do_meridian_flip is not UNSET:
            field_dict["DoMeridianFlip"] = do_meridian_flip
        if disable_simple_sequencer is not UNSET:
            field_dict["DisableSimpleSequencer"] = disable_simple_sequencer

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        estimated_download_time = d.pop("EstimatedDownloadTime", UNSET)

        template_path = d.pop("TemplatePath", UNSET)

        time_span_in_ticks = d.pop("TimeSpanInTicks", UNSET)

        park_mount_at_sequence_end = d.pop("ParkMountAtSequenceEnd", UNSET)

        close_dome_shutter_at_sequence_end = d.pop("CloseDomeShutterAtSequenceEnd", UNSET)

        park_dome_at_sequence_end = d.pop("ParkDomeAtSequenceEnd", UNSET)

        warm_cam_at_sequence_end = d.pop("WarmCamAtSequenceEnd", UNSET)

        default_sequence_folder = d.pop("DefaultSequenceFolder", UNSET)

        startup_sequence_template = d.pop("StartupSequenceTemplate", UNSET)

        sequencer_templates_folder = d.pop("SequencerTemplatesFolder", UNSET)

        sequencer_targets_folder = d.pop("SequencerTargetsFolder", UNSET)

        collapse_sequencer_templates_by_default = d.pop("CollapseSequencerTemplatesByDefault", UNSET)

        cool_camera_at_sequence_start = d.pop("CoolCameraAtSequenceStart", UNSET)

        unpar_mount_at_sequence_start = d.pop("UnparMountAtSequenceStart", UNSET)

        open_dome_shutter_at_sequence_start = d.pop("OpenDomeShutterAtSequenceStart", UNSET)

        do_meridian_flip = d.pop("DoMeridianFlip", UNSET)

        disable_simple_sequencer = d.pop("DisableSimpleSequencer", UNSET)

        profile_info_response_sequence_settings = cls(
            estimated_download_time=estimated_download_time,
            template_path=template_path,
            time_span_in_ticks=time_span_in_ticks,
            park_mount_at_sequence_end=park_mount_at_sequence_end,
            close_dome_shutter_at_sequence_end=close_dome_shutter_at_sequence_end,
            park_dome_at_sequence_end=park_dome_at_sequence_end,
            warm_cam_at_sequence_end=warm_cam_at_sequence_end,
            default_sequence_folder=default_sequence_folder,
            startup_sequence_template=startup_sequence_template,
            sequencer_templates_folder=sequencer_templates_folder,
            sequencer_targets_folder=sequencer_targets_folder,
            collapse_sequencer_templates_by_default=collapse_sequencer_templates_by_default,
            cool_camera_at_sequence_start=cool_camera_at_sequence_start,
            unpar_mount_at_sequence_start=unpar_mount_at_sequence_start,
            open_dome_shutter_at_sequence_start=open_dome_shutter_at_sequence_start,
            do_meridian_flip=do_meridian_flip,
            disable_simple_sequencer=disable_simple_sequencer,
        )

        profile_info_response_sequence_settings.additional_properties = d
        return profile_info_response_sequence_settings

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
