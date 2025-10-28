from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.camera_info_response_camera_state import CameraInfoResponseCameraState
from ..models.camera_info_response_sensor_type import CameraInfoResponseSensorType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.camera_info_response_binning_modes_item import CameraInfoResponseBinningModesItem


T = TypeVar("T", bound="CameraInfoResponse")


@_attrs_define
class CameraInfoResponse:
    """
    Attributes:
        target_temp (float | Unset):
        at_target_temp (bool | Unset):
        can_set_temperature (bool | Unset):
        has_shutter (bool | Unset):
        temperature (float | Unset):
        gain (int | Unset):
        default_gain (int | Unset):
        electrons_per_adu (float | Unset):
        bin_x (int | Unset):
        bit_depth (int | Unset):
        bin_y (int | Unset):
        can_set_offset (bool | Unset):
        can_get_gain (bool | Unset):
        offset_min (int | Unset):
        offset_max (int | Unset):
        offset (int | Unset):
        default_offset (int | Unset):
        usb_limit (int | Unset):
        is_sub_sample_enabled (bool | Unset):
        camera_state (CameraInfoResponseCameraState | Unset):
        x_size (int | Unset):
        y_size (int | Unset):
        pixel_size (float | Unset):
        battery (int | Unset):
        gain_min (int | Unset):
        gain_max (int | Unset):
        can_set_gain (bool | Unset):
        gains (list[Any] | Unset):
        cooler_on (bool | Unset):
        cooler_power (float | Unset):
        has_dew_heater (bool | Unset):
        dew_heater_on (bool | Unset):
        can_sub_sample (bool | Unset):
        sub_sample_x (int | Unset):
        sub_sample_y (int | Unset):
        sub_sample_width (int | Unset):
        sub_sample_height (int | Unset):
        temperature_set_point (float | Unset):
        readout_modes (list[str] | Unset):
        readout_mode (int | Unset):
        readout_mode_for_snap_images (int | Unset):
        readout_mode_for_normal_images (int | Unset):
        is_exposing (bool | Unset):
        exposure_end_time (str | Unset):
        last_download_time (float | Unset):
        sensor_type (CameraInfoResponseSensorType | Unset):
        bayer_offset_x (int | Unset):
        bayer_offset_y (int | Unset):
        binning_modes (list[CameraInfoResponseBinningModesItem] | Unset):
        exposure_max (float | Unset):
        exposure_min (float | Unset):
        live_view_enabled (bool | Unset):
        can_show_live_view (bool | Unset):
        supported_actions (list[str] | Unset):
        can_set_usb_limit (bool | Unset):
        usb_limit_min (int | Unset):
        usb_limit_max (int | Unset):
        connected (bool | Unset):
        name (str | Unset):
        display_name (str | Unset):
        device_id (str | Unset):
    """

    target_temp: float | Unset = UNSET
    at_target_temp: bool | Unset = UNSET
    can_set_temperature: bool | Unset = UNSET
    has_shutter: bool | Unset = UNSET
    temperature: float | Unset = UNSET
    gain: int | Unset = UNSET
    default_gain: int | Unset = UNSET
    electrons_per_adu: float | Unset = UNSET
    bin_x: int | Unset = UNSET
    bit_depth: int | Unset = UNSET
    bin_y: int | Unset = UNSET
    can_set_offset: bool | Unset = UNSET
    can_get_gain: bool | Unset = UNSET
    offset_min: int | Unset = UNSET
    offset_max: int | Unset = UNSET
    offset: int | Unset = UNSET
    default_offset: int | Unset = UNSET
    usb_limit: int | Unset = UNSET
    is_sub_sample_enabled: bool | Unset = UNSET
    camera_state: CameraInfoResponseCameraState | Unset = UNSET
    x_size: int | Unset = UNSET
    y_size: int | Unset = UNSET
    pixel_size: float | Unset = UNSET
    battery: int | Unset = UNSET
    gain_min: int | Unset = UNSET
    gain_max: int | Unset = UNSET
    can_set_gain: bool | Unset = UNSET
    gains: list[Any] | Unset = UNSET
    cooler_on: bool | Unset = UNSET
    cooler_power: float | Unset = UNSET
    has_dew_heater: bool | Unset = UNSET
    dew_heater_on: bool | Unset = UNSET
    can_sub_sample: bool | Unset = UNSET
    sub_sample_x: int | Unset = UNSET
    sub_sample_y: int | Unset = UNSET
    sub_sample_width: int | Unset = UNSET
    sub_sample_height: int | Unset = UNSET
    temperature_set_point: float | Unset = UNSET
    readout_modes: list[str] | Unset = UNSET
    readout_mode: int | Unset = UNSET
    readout_mode_for_snap_images: int | Unset = UNSET
    readout_mode_for_normal_images: int | Unset = UNSET
    is_exposing: bool | Unset = UNSET
    exposure_end_time: str | Unset = UNSET
    last_download_time: float | Unset = UNSET
    sensor_type: CameraInfoResponseSensorType | Unset = UNSET
    bayer_offset_x: int | Unset = UNSET
    bayer_offset_y: int | Unset = UNSET
    binning_modes: list[CameraInfoResponseBinningModesItem] | Unset = UNSET
    exposure_max: float | Unset = UNSET
    exposure_min: float | Unset = UNSET
    live_view_enabled: bool | Unset = UNSET
    can_show_live_view: bool | Unset = UNSET
    supported_actions: list[str] | Unset = UNSET
    can_set_usb_limit: bool | Unset = UNSET
    usb_limit_min: int | Unset = UNSET
    usb_limit_max: int | Unset = UNSET
    connected: bool | Unset = UNSET
    name: str | Unset = UNSET
    display_name: str | Unset = UNSET
    device_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        target_temp = self.target_temp

        at_target_temp = self.at_target_temp

        can_set_temperature = self.can_set_temperature

        has_shutter = self.has_shutter

        temperature = self.temperature

        gain = self.gain

        default_gain = self.default_gain

        electrons_per_adu = self.electrons_per_adu

        bin_x = self.bin_x

        bit_depth = self.bit_depth

        bin_y = self.bin_y

        can_set_offset = self.can_set_offset

        can_get_gain = self.can_get_gain

        offset_min = self.offset_min

        offset_max = self.offset_max

        offset = self.offset

        default_offset = self.default_offset

        usb_limit = self.usb_limit

        is_sub_sample_enabled = self.is_sub_sample_enabled

        camera_state: str | Unset = UNSET
        if not isinstance(self.camera_state, Unset):
            camera_state = self.camera_state.value

        x_size = self.x_size

        y_size = self.y_size

        pixel_size = self.pixel_size

        battery = self.battery

        gain_min = self.gain_min

        gain_max = self.gain_max

        can_set_gain = self.can_set_gain

        gains: list[Any] | Unset = UNSET
        if not isinstance(self.gains, Unset):
            gains = self.gains

        cooler_on = self.cooler_on

        cooler_power = self.cooler_power

        has_dew_heater = self.has_dew_heater

        dew_heater_on = self.dew_heater_on

        can_sub_sample = self.can_sub_sample

        sub_sample_x = self.sub_sample_x

        sub_sample_y = self.sub_sample_y

        sub_sample_width = self.sub_sample_width

        sub_sample_height = self.sub_sample_height

        temperature_set_point = self.temperature_set_point

        readout_modes: list[str] | Unset = UNSET
        if not isinstance(self.readout_modes, Unset):
            readout_modes = self.readout_modes

        readout_mode = self.readout_mode

        readout_mode_for_snap_images = self.readout_mode_for_snap_images

        readout_mode_for_normal_images = self.readout_mode_for_normal_images

        is_exposing = self.is_exposing

        exposure_end_time = self.exposure_end_time

        last_download_time = self.last_download_time

        sensor_type: str | Unset = UNSET
        if not isinstance(self.sensor_type, Unset):
            sensor_type = self.sensor_type.value

        bayer_offset_x = self.bayer_offset_x

        bayer_offset_y = self.bayer_offset_y

        binning_modes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.binning_modes, Unset):
            binning_modes = []
            for binning_modes_item_data in self.binning_modes:
                binning_modes_item = binning_modes_item_data.to_dict()
                binning_modes.append(binning_modes_item)

        exposure_max = self.exposure_max

        exposure_min = self.exposure_min

        live_view_enabled = self.live_view_enabled

        can_show_live_view = self.can_show_live_view

        supported_actions: list[str] | Unset = UNSET
        if not isinstance(self.supported_actions, Unset):
            supported_actions = self.supported_actions

        can_set_usb_limit = self.can_set_usb_limit

        usb_limit_min = self.usb_limit_min

        usb_limit_max = self.usb_limit_max

        connected = self.connected

        name = self.name

        display_name = self.display_name

        device_id = self.device_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if target_temp is not UNSET:
            field_dict["TargetTemp"] = target_temp
        if at_target_temp is not UNSET:
            field_dict["AtTargetTemp"] = at_target_temp
        if can_set_temperature is not UNSET:
            field_dict["CanSetTemperature"] = can_set_temperature
        if has_shutter is not UNSET:
            field_dict["HasShutter"] = has_shutter
        if temperature is not UNSET:
            field_dict["Temperature"] = temperature
        if gain is not UNSET:
            field_dict["Gain"] = gain
        if default_gain is not UNSET:
            field_dict["DefaultGain"] = default_gain
        if electrons_per_adu is not UNSET:
            field_dict["ElectronsPerADU"] = electrons_per_adu
        if bin_x is not UNSET:
            field_dict["BinX"] = bin_x
        if bit_depth is not UNSET:
            field_dict["BitDepth"] = bit_depth
        if bin_y is not UNSET:
            field_dict["BinY"] = bin_y
        if can_set_offset is not UNSET:
            field_dict["CanSetOffset"] = can_set_offset
        if can_get_gain is not UNSET:
            field_dict["CanGetGain"] = can_get_gain
        if offset_min is not UNSET:
            field_dict["OffsetMin"] = offset_min
        if offset_max is not UNSET:
            field_dict["OffsetMax"] = offset_max
        if offset is not UNSET:
            field_dict["Offset"] = offset
        if default_offset is not UNSET:
            field_dict["DefaultOffset"] = default_offset
        if usb_limit is not UNSET:
            field_dict["USBLimit"] = usb_limit
        if is_sub_sample_enabled is not UNSET:
            field_dict["IsSubSampleEnabled"] = is_sub_sample_enabled
        if camera_state is not UNSET:
            field_dict["CameraState"] = camera_state
        if x_size is not UNSET:
            field_dict["XSize"] = x_size
        if y_size is not UNSET:
            field_dict["YSize"] = y_size
        if pixel_size is not UNSET:
            field_dict["PixelSize"] = pixel_size
        if battery is not UNSET:
            field_dict["Battery"] = battery
        if gain_min is not UNSET:
            field_dict["GainMin"] = gain_min
        if gain_max is not UNSET:
            field_dict["GainMax"] = gain_max
        if can_set_gain is not UNSET:
            field_dict["CanSetGain"] = can_set_gain
        if gains is not UNSET:
            field_dict["Gains"] = gains
        if cooler_on is not UNSET:
            field_dict["CoolerOn"] = cooler_on
        if cooler_power is not UNSET:
            field_dict["CoolerPower"] = cooler_power
        if has_dew_heater is not UNSET:
            field_dict["HasDewHeater"] = has_dew_heater
        if dew_heater_on is not UNSET:
            field_dict["DewHeaterOn"] = dew_heater_on
        if can_sub_sample is not UNSET:
            field_dict["CanSubSample"] = can_sub_sample
        if sub_sample_x is not UNSET:
            field_dict["SubSampleX"] = sub_sample_x
        if sub_sample_y is not UNSET:
            field_dict["SubSampleY"] = sub_sample_y
        if sub_sample_width is not UNSET:
            field_dict["SubSampleWidth"] = sub_sample_width
        if sub_sample_height is not UNSET:
            field_dict["SubSampleHeight"] = sub_sample_height
        if temperature_set_point is not UNSET:
            field_dict["TemperatureSetPoint"] = temperature_set_point
        if readout_modes is not UNSET:
            field_dict["ReadoutModes"] = readout_modes
        if readout_mode is not UNSET:
            field_dict["ReadoutMode"] = readout_mode
        if readout_mode_for_snap_images is not UNSET:
            field_dict["ReadoutModeForSnapImages"] = readout_mode_for_snap_images
        if readout_mode_for_normal_images is not UNSET:
            field_dict["ReadoutModeForNormalImages"] = readout_mode_for_normal_images
        if is_exposing is not UNSET:
            field_dict["IsExposing"] = is_exposing
        if exposure_end_time is not UNSET:
            field_dict["ExposureEndTime"] = exposure_end_time
        if last_download_time is not UNSET:
            field_dict["LastDownloadTime"] = last_download_time
        if sensor_type is not UNSET:
            field_dict["SensorType"] = sensor_type
        if bayer_offset_x is not UNSET:
            field_dict["BayerOffsetX"] = bayer_offset_x
        if bayer_offset_y is not UNSET:
            field_dict["BayerOffsetY"] = bayer_offset_y
        if binning_modes is not UNSET:
            field_dict["BinningModes"] = binning_modes
        if exposure_max is not UNSET:
            field_dict["ExposureMax"] = exposure_max
        if exposure_min is not UNSET:
            field_dict["ExposureMin"] = exposure_min
        if live_view_enabled is not UNSET:
            field_dict["LiveViewEnabled"] = live_view_enabled
        if can_show_live_view is not UNSET:
            field_dict["CanShowLiveView"] = can_show_live_view
        if supported_actions is not UNSET:
            field_dict["SupportedActions"] = supported_actions
        if can_set_usb_limit is not UNSET:
            field_dict["CanSetUSBLimit"] = can_set_usb_limit
        if usb_limit_min is not UNSET:
            field_dict["USBLimitMin"] = usb_limit_min
        if usb_limit_max is not UNSET:
            field_dict["USBLimitMax"] = usb_limit_max
        if connected is not UNSET:
            field_dict["Connected"] = connected
        if name is not UNSET:
            field_dict["Name"] = name
        if display_name is not UNSET:
            field_dict["DisplayName"] = display_name
        if device_id is not UNSET:
            field_dict["DeviceId"] = device_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.camera_info_response_binning_modes_item import CameraInfoResponseBinningModesItem

        d = dict(src_dict)
        target_temp = d.pop("TargetTemp", UNSET)

        at_target_temp = d.pop("AtTargetTemp", UNSET)

        can_set_temperature = d.pop("CanSetTemperature", UNSET)

        has_shutter = d.pop("HasShutter", UNSET)

        temperature = d.pop("Temperature", UNSET)

        gain = d.pop("Gain", UNSET)

        default_gain = d.pop("DefaultGain", UNSET)

        electrons_per_adu = d.pop("ElectronsPerADU", UNSET)

        bin_x = d.pop("BinX", UNSET)

        bit_depth = d.pop("BitDepth", UNSET)

        bin_y = d.pop("BinY", UNSET)

        can_set_offset = d.pop("CanSetOffset", UNSET)

        can_get_gain = d.pop("CanGetGain", UNSET)

        offset_min = d.pop("OffsetMin", UNSET)

        offset_max = d.pop("OffsetMax", UNSET)

        offset = d.pop("Offset", UNSET)

        default_offset = d.pop("DefaultOffset", UNSET)

        usb_limit = d.pop("USBLimit", UNSET)

        is_sub_sample_enabled = d.pop("IsSubSampleEnabled", UNSET)

        _camera_state = d.pop("CameraState", UNSET)
        camera_state: CameraInfoResponseCameraState | Unset
        if isinstance(_camera_state, Unset):
            camera_state = UNSET
        else:
            camera_state = CameraInfoResponseCameraState(_camera_state)

        x_size = d.pop("XSize", UNSET)

        y_size = d.pop("YSize", UNSET)

        pixel_size = d.pop("PixelSize", UNSET)

        battery = d.pop("Battery", UNSET)

        gain_min = d.pop("GainMin", UNSET)

        gain_max = d.pop("GainMax", UNSET)

        can_set_gain = d.pop("CanSetGain", UNSET)

        gains = cast(list[Any], d.pop("Gains", UNSET))

        cooler_on = d.pop("CoolerOn", UNSET)

        cooler_power = d.pop("CoolerPower", UNSET)

        has_dew_heater = d.pop("HasDewHeater", UNSET)

        dew_heater_on = d.pop("DewHeaterOn", UNSET)

        can_sub_sample = d.pop("CanSubSample", UNSET)

        sub_sample_x = d.pop("SubSampleX", UNSET)

        sub_sample_y = d.pop("SubSampleY", UNSET)

        sub_sample_width = d.pop("SubSampleWidth", UNSET)

        sub_sample_height = d.pop("SubSampleHeight", UNSET)

        temperature_set_point = d.pop("TemperatureSetPoint", UNSET)

        readout_modes = cast(list[str], d.pop("ReadoutModes", UNSET))

        readout_mode = d.pop("ReadoutMode", UNSET)

        readout_mode_for_snap_images = d.pop("ReadoutModeForSnapImages", UNSET)

        readout_mode_for_normal_images = d.pop("ReadoutModeForNormalImages", UNSET)

        is_exposing = d.pop("IsExposing", UNSET)

        exposure_end_time = d.pop("ExposureEndTime", UNSET)

        last_download_time = d.pop("LastDownloadTime", UNSET)

        _sensor_type = d.pop("SensorType", UNSET)
        sensor_type: CameraInfoResponseSensorType | Unset
        if isinstance(_sensor_type, Unset):
            sensor_type = UNSET
        else:
            sensor_type = CameraInfoResponseSensorType(_sensor_type)

        bayer_offset_x = d.pop("BayerOffsetX", UNSET)

        bayer_offset_y = d.pop("BayerOffsetY", UNSET)

        binning_modes = []
        _binning_modes = d.pop("BinningModes", UNSET)
        for binning_modes_item_data in _binning_modes or []:
            binning_modes_item = CameraInfoResponseBinningModesItem.from_dict(binning_modes_item_data)

            binning_modes.append(binning_modes_item)

        exposure_max = d.pop("ExposureMax", UNSET)

        exposure_min = d.pop("ExposureMin", UNSET)

        live_view_enabled = d.pop("LiveViewEnabled", UNSET)

        can_show_live_view = d.pop("CanShowLiveView", UNSET)

        supported_actions = cast(list[str], d.pop("SupportedActions", UNSET))

        can_set_usb_limit = d.pop("CanSetUSBLimit", UNSET)

        usb_limit_min = d.pop("USBLimitMin", UNSET)

        usb_limit_max = d.pop("USBLimitMax", UNSET)

        connected = d.pop("Connected", UNSET)

        name = d.pop("Name", UNSET)

        display_name = d.pop("DisplayName", UNSET)

        device_id = d.pop("DeviceId", UNSET)

        camera_info_response = cls(
            target_temp=target_temp,
            at_target_temp=at_target_temp,
            can_set_temperature=can_set_temperature,
            has_shutter=has_shutter,
            temperature=temperature,
            gain=gain,
            default_gain=default_gain,
            electrons_per_adu=electrons_per_adu,
            bin_x=bin_x,
            bit_depth=bit_depth,
            bin_y=bin_y,
            can_set_offset=can_set_offset,
            can_get_gain=can_get_gain,
            offset_min=offset_min,
            offset_max=offset_max,
            offset=offset,
            default_offset=default_offset,
            usb_limit=usb_limit,
            is_sub_sample_enabled=is_sub_sample_enabled,
            camera_state=camera_state,
            x_size=x_size,
            y_size=y_size,
            pixel_size=pixel_size,
            battery=battery,
            gain_min=gain_min,
            gain_max=gain_max,
            can_set_gain=can_set_gain,
            gains=gains,
            cooler_on=cooler_on,
            cooler_power=cooler_power,
            has_dew_heater=has_dew_heater,
            dew_heater_on=dew_heater_on,
            can_sub_sample=can_sub_sample,
            sub_sample_x=sub_sample_x,
            sub_sample_y=sub_sample_y,
            sub_sample_width=sub_sample_width,
            sub_sample_height=sub_sample_height,
            temperature_set_point=temperature_set_point,
            readout_modes=readout_modes,
            readout_mode=readout_mode,
            readout_mode_for_snap_images=readout_mode_for_snap_images,
            readout_mode_for_normal_images=readout_mode_for_normal_images,
            is_exposing=is_exposing,
            exposure_end_time=exposure_end_time,
            last_download_time=last_download_time,
            sensor_type=sensor_type,
            bayer_offset_x=bayer_offset_x,
            bayer_offset_y=bayer_offset_y,
            binning_modes=binning_modes,
            exposure_max=exposure_max,
            exposure_min=exposure_min,
            live_view_enabled=live_view_enabled,
            can_show_live_view=can_show_live_view,
            supported_actions=supported_actions,
            can_set_usb_limit=can_set_usb_limit,
            usb_limit_min=usb_limit_min,
            usb_limit_max=usb_limit_max,
            connected=connected,
            name=name,
            display_name=display_name,
            device_id=device_id,
        )

        camera_info_response.additional_properties = d
        return camera_info_response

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
