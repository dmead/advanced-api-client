from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.mount_info_response_alignment_mode import MountInfoResponseAlignmentMode
from ..models.mount_info_response_equatorial_system import MountInfoResponseEquatorialSystem
from ..models.mount_info_response_side_of_pier import MountInfoResponseSideOfPier
from ..models.mount_info_response_tracking_modes_item import MountInfoResponseTrackingModesItem
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.mount_info_response_coordinates import MountInfoResponseCoordinates
    from ..models.mount_info_response_primary_axis_rates_item import MountInfoResponsePrimaryAxisRatesItem
    from ..models.mount_info_response_secondary_axis_rates_item import MountInfoResponseSecondaryAxisRatesItem
    from ..models.mount_info_response_tracking_rate import MountInfoResponseTrackingRate


T = TypeVar("T", bound="MountInfoResponse")


@_attrs_define
class MountInfoResponse:
    """
    Attributes:
        connected (bool):
        name (str):
        display_name (str):
        device_id (str):
        sidereal_time (float | Unset):
        right_ascension (float | Unset):
        declination (float | Unset):
        site_latitude (float | Unset):
        site_longitude (float | Unset):
        site_elevation (float | Unset):
        right_ascension_string (str | Unset):
        declination_string (str | Unset):
        coordinates (MountInfoResponseCoordinates | Unset):
        time_to_meridian_flip (float | Unset):
        side_of_pier (MountInfoResponseSideOfPier | Unset):
        altitude (float | Unset):
        altitude_string (str | Unset):
        azimuth (float | Unset):
        azimuth_string (str | Unset):
        sidereal_time_string (str | Unset):
        hours_to_meridian_string (str | Unset):
        at_park (bool | Unset):
        tracking_rate (MountInfoResponseTrackingRate | Unset):
        tracking_enabled (bool | Unset):
        tracking_modes (list[MountInfoResponseTrackingModesItem] | Unset):
        at_home (bool | Unset):
        can_find_home (bool | Unset):
        can_park (bool | Unset):
        can_set_park (bool | Unset):
        can_set_tracking_enabled (bool | Unset):
        can_set_declination_rate (bool | Unset):
        can_set_right_ascension_rate (bool | Unset):
        equatorial_system (MountInfoResponseEquatorialSystem | Unset):
        has_unknown_epoch (bool | Unset):
        time_to_meridian_flip_string (str | Unset):
        slewing (bool | Unset):
        guide_rate_right_ascension_arcsec_per_sec (float | Unset):
        guide_rate_declination_arcsec_per_sec (float | Unset):
        can_move_primary_axis (bool | Unset):
        can_move_secondary_axis (bool | Unset):
        primary_axis_rates (list[MountInfoResponsePrimaryAxisRatesItem] | Unset):
        secondary_axis_rates (list[MountInfoResponseSecondaryAxisRatesItem] | Unset):
        supported_actions (list[str] | Unset):
        alignment_mode (MountInfoResponseAlignmentMode | Unset):
        can_pulse_guide (bool | Unset):
        is_pulse_guiding (bool | Unset):
        can_set_pier_side (bool | Unset):
        can_slew (bool | Unset):
        utc_date (str | Unset):
    """

    connected: bool
    name: str
    display_name: str
    device_id: str
    sidereal_time: float | Unset = UNSET
    right_ascension: float | Unset = UNSET
    declination: float | Unset = UNSET
    site_latitude: float | Unset = UNSET
    site_longitude: float | Unset = UNSET
    site_elevation: float | Unset = UNSET
    right_ascension_string: str | Unset = UNSET
    declination_string: str | Unset = UNSET
    coordinates: MountInfoResponseCoordinates | Unset = UNSET
    time_to_meridian_flip: float | Unset = UNSET
    side_of_pier: MountInfoResponseSideOfPier | Unset = UNSET
    altitude: float | Unset = UNSET
    altitude_string: str | Unset = UNSET
    azimuth: float | Unset = UNSET
    azimuth_string: str | Unset = UNSET
    sidereal_time_string: str | Unset = UNSET
    hours_to_meridian_string: str | Unset = UNSET
    at_park: bool | Unset = UNSET
    tracking_rate: MountInfoResponseTrackingRate | Unset = UNSET
    tracking_enabled: bool | Unset = UNSET
    tracking_modes: list[MountInfoResponseTrackingModesItem] | Unset = UNSET
    at_home: bool | Unset = UNSET
    can_find_home: bool | Unset = UNSET
    can_park: bool | Unset = UNSET
    can_set_park: bool | Unset = UNSET
    can_set_tracking_enabled: bool | Unset = UNSET
    can_set_declination_rate: bool | Unset = UNSET
    can_set_right_ascension_rate: bool | Unset = UNSET
    equatorial_system: MountInfoResponseEquatorialSystem | Unset = UNSET
    has_unknown_epoch: bool | Unset = UNSET
    time_to_meridian_flip_string: str | Unset = UNSET
    slewing: bool | Unset = UNSET
    guide_rate_right_ascension_arcsec_per_sec: float | Unset = UNSET
    guide_rate_declination_arcsec_per_sec: float | Unset = UNSET
    can_move_primary_axis: bool | Unset = UNSET
    can_move_secondary_axis: bool | Unset = UNSET
    primary_axis_rates: list[MountInfoResponsePrimaryAxisRatesItem] | Unset = UNSET
    secondary_axis_rates: list[MountInfoResponseSecondaryAxisRatesItem] | Unset = UNSET
    supported_actions: list[str] | Unset = UNSET
    alignment_mode: MountInfoResponseAlignmentMode | Unset = UNSET
    can_pulse_guide: bool | Unset = UNSET
    is_pulse_guiding: bool | Unset = UNSET
    can_set_pier_side: bool | Unset = UNSET
    can_slew: bool | Unset = UNSET
    utc_date: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        connected = self.connected

        name = self.name

        display_name = self.display_name

        device_id = self.device_id

        sidereal_time = self.sidereal_time

        right_ascension = self.right_ascension

        declination = self.declination

        site_latitude = self.site_latitude

        site_longitude = self.site_longitude

        site_elevation = self.site_elevation

        right_ascension_string = self.right_ascension_string

        declination_string = self.declination_string

        coordinates: dict[str, Any] | Unset = UNSET
        if not isinstance(self.coordinates, Unset):
            coordinates = self.coordinates.to_dict()

        time_to_meridian_flip = self.time_to_meridian_flip

        side_of_pier: str | Unset = UNSET
        if not isinstance(self.side_of_pier, Unset):
            side_of_pier = self.side_of_pier.value

        altitude = self.altitude

        altitude_string = self.altitude_string

        azimuth = self.azimuth

        azimuth_string = self.azimuth_string

        sidereal_time_string = self.sidereal_time_string

        hours_to_meridian_string = self.hours_to_meridian_string

        at_park = self.at_park

        tracking_rate: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tracking_rate, Unset):
            tracking_rate = self.tracking_rate.to_dict()

        tracking_enabled = self.tracking_enabled

        tracking_modes: list[str] | Unset = UNSET
        if not isinstance(self.tracking_modes, Unset):
            tracking_modes = []
            for tracking_modes_item_data in self.tracking_modes:
                tracking_modes_item = tracking_modes_item_data.value
                tracking_modes.append(tracking_modes_item)

        at_home = self.at_home

        can_find_home = self.can_find_home

        can_park = self.can_park

        can_set_park = self.can_set_park

        can_set_tracking_enabled = self.can_set_tracking_enabled

        can_set_declination_rate = self.can_set_declination_rate

        can_set_right_ascension_rate = self.can_set_right_ascension_rate

        equatorial_system: str | Unset = UNSET
        if not isinstance(self.equatorial_system, Unset):
            equatorial_system = self.equatorial_system.value

        has_unknown_epoch = self.has_unknown_epoch

        time_to_meridian_flip_string = self.time_to_meridian_flip_string

        slewing = self.slewing

        guide_rate_right_ascension_arcsec_per_sec = self.guide_rate_right_ascension_arcsec_per_sec

        guide_rate_declination_arcsec_per_sec = self.guide_rate_declination_arcsec_per_sec

        can_move_primary_axis = self.can_move_primary_axis

        can_move_secondary_axis = self.can_move_secondary_axis

        primary_axis_rates: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.primary_axis_rates, Unset):
            primary_axis_rates = []
            for primary_axis_rates_item_data in self.primary_axis_rates:
                primary_axis_rates_item = primary_axis_rates_item_data.to_dict()
                primary_axis_rates.append(primary_axis_rates_item)

        secondary_axis_rates: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.secondary_axis_rates, Unset):
            secondary_axis_rates = []
            for secondary_axis_rates_item_data in self.secondary_axis_rates:
                secondary_axis_rates_item = secondary_axis_rates_item_data.to_dict()
                secondary_axis_rates.append(secondary_axis_rates_item)

        supported_actions: list[str] | Unset = UNSET
        if not isinstance(self.supported_actions, Unset):
            supported_actions = self.supported_actions

        alignment_mode: str | Unset = UNSET
        if not isinstance(self.alignment_mode, Unset):
            alignment_mode = self.alignment_mode.value

        can_pulse_guide = self.can_pulse_guide

        is_pulse_guiding = self.is_pulse_guiding

        can_set_pier_side = self.can_set_pier_side

        can_slew = self.can_slew

        utc_date = self.utc_date

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "Connected": connected,
                "Name": name,
                "DisplayName": display_name,
                "DeviceId": device_id,
            }
        )
        if sidereal_time is not UNSET:
            field_dict["SiderealTime"] = sidereal_time
        if right_ascension is not UNSET:
            field_dict["RightAscension"] = right_ascension
        if declination is not UNSET:
            field_dict["Declination"] = declination
        if site_latitude is not UNSET:
            field_dict["SiteLatitude"] = site_latitude
        if site_longitude is not UNSET:
            field_dict["SiteLongitude"] = site_longitude
        if site_elevation is not UNSET:
            field_dict["SiteElevation"] = site_elevation
        if right_ascension_string is not UNSET:
            field_dict["RightAscensionString"] = right_ascension_string
        if declination_string is not UNSET:
            field_dict["DeclinationString"] = declination_string
        if coordinates is not UNSET:
            field_dict["Coordinates"] = coordinates
        if time_to_meridian_flip is not UNSET:
            field_dict["TimeToMeridianFlip"] = time_to_meridian_flip
        if side_of_pier is not UNSET:
            field_dict["SideOfPier"] = side_of_pier
        if altitude is not UNSET:
            field_dict["Altitude"] = altitude
        if altitude_string is not UNSET:
            field_dict["AltitudeString"] = altitude_string
        if azimuth is not UNSET:
            field_dict["Azimuth"] = azimuth
        if azimuth_string is not UNSET:
            field_dict["AzimuthString"] = azimuth_string
        if sidereal_time_string is not UNSET:
            field_dict["SiderealTimeString"] = sidereal_time_string
        if hours_to_meridian_string is not UNSET:
            field_dict["HoursToMeridianString"] = hours_to_meridian_string
        if at_park is not UNSET:
            field_dict["AtPark"] = at_park
        if tracking_rate is not UNSET:
            field_dict["TrackingRate"] = tracking_rate
        if tracking_enabled is not UNSET:
            field_dict["TrackingEnabled"] = tracking_enabled
        if tracking_modes is not UNSET:
            field_dict["TrackingModes"] = tracking_modes
        if at_home is not UNSET:
            field_dict["AtHome"] = at_home
        if can_find_home is not UNSET:
            field_dict["CanFindHome"] = can_find_home
        if can_park is not UNSET:
            field_dict["CanPark"] = can_park
        if can_set_park is not UNSET:
            field_dict["CanSetPark"] = can_set_park
        if can_set_tracking_enabled is not UNSET:
            field_dict["CanSetTrackingEnabled"] = can_set_tracking_enabled
        if can_set_declination_rate is not UNSET:
            field_dict["CanSetDeclinationRate"] = can_set_declination_rate
        if can_set_right_ascension_rate is not UNSET:
            field_dict["CanSetRightAscensionRate"] = can_set_right_ascension_rate
        if equatorial_system is not UNSET:
            field_dict["EquatorialSystem"] = equatorial_system
        if has_unknown_epoch is not UNSET:
            field_dict["HasUnknownEpoch"] = has_unknown_epoch
        if time_to_meridian_flip_string is not UNSET:
            field_dict["TimeToMeridianFlipString"] = time_to_meridian_flip_string
        if slewing is not UNSET:
            field_dict["Slewing"] = slewing
        if guide_rate_right_ascension_arcsec_per_sec is not UNSET:
            field_dict["GuideRateRightAscensionArcsecPerSec"] = guide_rate_right_ascension_arcsec_per_sec
        if guide_rate_declination_arcsec_per_sec is not UNSET:
            field_dict["GuideRateDeclinationArcsecPerSec"] = guide_rate_declination_arcsec_per_sec
        if can_move_primary_axis is not UNSET:
            field_dict["CanMovePrimaryAxis"] = can_move_primary_axis
        if can_move_secondary_axis is not UNSET:
            field_dict["CanMoveSecondaryAxis"] = can_move_secondary_axis
        if primary_axis_rates is not UNSET:
            field_dict["PrimaryAxisRates"] = primary_axis_rates
        if secondary_axis_rates is not UNSET:
            field_dict["SecondaryAxisRates"] = secondary_axis_rates
        if supported_actions is not UNSET:
            field_dict["SupportedActions"] = supported_actions
        if alignment_mode is not UNSET:
            field_dict["AlignmentMode"] = alignment_mode
        if can_pulse_guide is not UNSET:
            field_dict["CanPulseGuide"] = can_pulse_guide
        if is_pulse_guiding is not UNSET:
            field_dict["IsPulseGuiding"] = is_pulse_guiding
        if can_set_pier_side is not UNSET:
            field_dict["CanSetPierSide"] = can_set_pier_side
        if can_slew is not UNSET:
            field_dict["CanSlew"] = can_slew
        if utc_date is not UNSET:
            field_dict["UTCDate"] = utc_date

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.mount_info_response_coordinates import MountInfoResponseCoordinates
        from ..models.mount_info_response_primary_axis_rates_item import MountInfoResponsePrimaryAxisRatesItem
        from ..models.mount_info_response_secondary_axis_rates_item import MountInfoResponseSecondaryAxisRatesItem
        from ..models.mount_info_response_tracking_rate import MountInfoResponseTrackingRate

        d = dict(src_dict)
        connected = d.pop("Connected")

        name = d.pop("Name")

        display_name = d.pop("DisplayName")

        device_id = d.pop("DeviceId")

        sidereal_time = d.pop("SiderealTime", UNSET)

        right_ascension = d.pop("RightAscension", UNSET)

        declination = d.pop("Declination", UNSET)

        site_latitude = d.pop("SiteLatitude", UNSET)

        site_longitude = d.pop("SiteLongitude", UNSET)

        site_elevation = d.pop("SiteElevation", UNSET)

        right_ascension_string = d.pop("RightAscensionString", UNSET)

        declination_string = d.pop("DeclinationString", UNSET)

        _coordinates = d.pop("Coordinates", UNSET)
        coordinates: MountInfoResponseCoordinates | Unset
        if isinstance(_coordinates, Unset):
            coordinates = UNSET
        else:
            coordinates = MountInfoResponseCoordinates.from_dict(_coordinates)

        time_to_meridian_flip = d.pop("TimeToMeridianFlip", UNSET)

        _side_of_pier = d.pop("SideOfPier", UNSET)
        side_of_pier: MountInfoResponseSideOfPier | Unset
        if isinstance(_side_of_pier, Unset):
            side_of_pier = UNSET
        else:
            side_of_pier = MountInfoResponseSideOfPier(_side_of_pier)

        altitude = d.pop("Altitude", UNSET)

        altitude_string = d.pop("AltitudeString", UNSET)

        azimuth = d.pop("Azimuth", UNSET)

        azimuth_string = d.pop("AzimuthString", UNSET)

        sidereal_time_string = d.pop("SiderealTimeString", UNSET)

        hours_to_meridian_string = d.pop("HoursToMeridianString", UNSET)

        at_park = d.pop("AtPark", UNSET)

        _tracking_rate = d.pop("TrackingRate", UNSET)
        tracking_rate: MountInfoResponseTrackingRate | Unset
        if isinstance(_tracking_rate, Unset):
            tracking_rate = UNSET
        else:
            tracking_rate = MountInfoResponseTrackingRate.from_dict(_tracking_rate)

        tracking_enabled = d.pop("TrackingEnabled", UNSET)

        tracking_modes = []
        _tracking_modes = d.pop("TrackingModes", UNSET)
        for tracking_modes_item_data in _tracking_modes or []:
            tracking_modes_item = MountInfoResponseTrackingModesItem(tracking_modes_item_data)

            tracking_modes.append(tracking_modes_item)

        at_home = d.pop("AtHome", UNSET)

        can_find_home = d.pop("CanFindHome", UNSET)

        can_park = d.pop("CanPark", UNSET)

        can_set_park = d.pop("CanSetPark", UNSET)

        can_set_tracking_enabled = d.pop("CanSetTrackingEnabled", UNSET)

        can_set_declination_rate = d.pop("CanSetDeclinationRate", UNSET)

        can_set_right_ascension_rate = d.pop("CanSetRightAscensionRate", UNSET)

        _equatorial_system = d.pop("EquatorialSystem", UNSET)
        equatorial_system: MountInfoResponseEquatorialSystem | Unset
        if isinstance(_equatorial_system, Unset):
            equatorial_system = UNSET
        else:
            equatorial_system = MountInfoResponseEquatorialSystem(_equatorial_system)

        has_unknown_epoch = d.pop("HasUnknownEpoch", UNSET)

        time_to_meridian_flip_string = d.pop("TimeToMeridianFlipString", UNSET)

        slewing = d.pop("Slewing", UNSET)

        guide_rate_right_ascension_arcsec_per_sec = d.pop("GuideRateRightAscensionArcsecPerSec", UNSET)

        guide_rate_declination_arcsec_per_sec = d.pop("GuideRateDeclinationArcsecPerSec", UNSET)

        can_move_primary_axis = d.pop("CanMovePrimaryAxis", UNSET)

        can_move_secondary_axis = d.pop("CanMoveSecondaryAxis", UNSET)

        primary_axis_rates = []
        _primary_axis_rates = d.pop("PrimaryAxisRates", UNSET)
        for primary_axis_rates_item_data in _primary_axis_rates or []:
            primary_axis_rates_item = MountInfoResponsePrimaryAxisRatesItem.from_dict(primary_axis_rates_item_data)

            primary_axis_rates.append(primary_axis_rates_item)

        secondary_axis_rates = []
        _secondary_axis_rates = d.pop("SecondaryAxisRates", UNSET)
        for secondary_axis_rates_item_data in _secondary_axis_rates or []:
            secondary_axis_rates_item = MountInfoResponseSecondaryAxisRatesItem.from_dict(
                secondary_axis_rates_item_data
            )

            secondary_axis_rates.append(secondary_axis_rates_item)

        supported_actions = cast(list[str], d.pop("SupportedActions", UNSET))

        _alignment_mode = d.pop("AlignmentMode", UNSET)
        alignment_mode: MountInfoResponseAlignmentMode | Unset
        if isinstance(_alignment_mode, Unset):
            alignment_mode = UNSET
        else:
            alignment_mode = MountInfoResponseAlignmentMode(_alignment_mode)

        can_pulse_guide = d.pop("CanPulseGuide", UNSET)

        is_pulse_guiding = d.pop("IsPulseGuiding", UNSET)

        can_set_pier_side = d.pop("CanSetPierSide", UNSET)

        can_slew = d.pop("CanSlew", UNSET)

        utc_date = d.pop("UTCDate", UNSET)

        mount_info_response = cls(
            connected=connected,
            name=name,
            display_name=display_name,
            device_id=device_id,
            sidereal_time=sidereal_time,
            right_ascension=right_ascension,
            declination=declination,
            site_latitude=site_latitude,
            site_longitude=site_longitude,
            site_elevation=site_elevation,
            right_ascension_string=right_ascension_string,
            declination_string=declination_string,
            coordinates=coordinates,
            time_to_meridian_flip=time_to_meridian_flip,
            side_of_pier=side_of_pier,
            altitude=altitude,
            altitude_string=altitude_string,
            azimuth=azimuth,
            azimuth_string=azimuth_string,
            sidereal_time_string=sidereal_time_string,
            hours_to_meridian_string=hours_to_meridian_string,
            at_park=at_park,
            tracking_rate=tracking_rate,
            tracking_enabled=tracking_enabled,
            tracking_modes=tracking_modes,
            at_home=at_home,
            can_find_home=can_find_home,
            can_park=can_park,
            can_set_park=can_set_park,
            can_set_tracking_enabled=can_set_tracking_enabled,
            can_set_declination_rate=can_set_declination_rate,
            can_set_right_ascension_rate=can_set_right_ascension_rate,
            equatorial_system=equatorial_system,
            has_unknown_epoch=has_unknown_epoch,
            time_to_meridian_flip_string=time_to_meridian_flip_string,
            slewing=slewing,
            guide_rate_right_ascension_arcsec_per_sec=guide_rate_right_ascension_arcsec_per_sec,
            guide_rate_declination_arcsec_per_sec=guide_rate_declination_arcsec_per_sec,
            can_move_primary_axis=can_move_primary_axis,
            can_move_secondary_axis=can_move_secondary_axis,
            primary_axis_rates=primary_axis_rates,
            secondary_axis_rates=secondary_axis_rates,
            supported_actions=supported_actions,
            alignment_mode=alignment_mode,
            can_pulse_guide=can_pulse_guide,
            is_pulse_guiding=is_pulse_guiding,
            can_set_pier_side=can_set_pier_side,
            can_slew=can_slew,
            utc_date=utc_date,
        )

        mount_info_response.additional_properties = d
        return mount_info_response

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
