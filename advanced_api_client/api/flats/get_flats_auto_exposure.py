from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_flats_auto_exposure_response_200 import GetFlatsAutoExposureResponse200
from ...models.get_flats_auto_exposure_response_400 import GetFlatsAutoExposureResponse400
from ...models.unknown_error import UnknownError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    count: int,
    brightness: float,
    min_exposure: float | Unset = UNSET,
    max_exposure: float | Unset = UNSET,
    histogram_mean: float | Unset = UNSET,
    mean_tolerance: float | Unset = UNSET,
    filter_id: int | Unset = UNSET,
    binning: str | Unset = UNSET,
    gain: int | Unset = UNSET,
    offset: int | Unset = UNSET,
    keep_closed: bool | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["count"] = count

    params["brightness"] = brightness

    params["minExposure"] = min_exposure

    params["maxExposure"] = max_exposure

    params["histogramMean"] = histogram_mean

    params["meanTolerance"] = mean_tolerance

    params["filterId"] = filter_id

    params["binning"] = binning

    params["gain"] = gain

    params["offset"] = offset

    params["keepClosed"] = keep_closed

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/flats/auto-exposure",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetFlatsAutoExposureResponse200 | GetFlatsAutoExposureResponse400 | UnknownError | None:
    if response.status_code == 200:
        response_200 = GetFlatsAutoExposureResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = GetFlatsAutoExposureResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 500:
        response_500 = UnknownError.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[GetFlatsAutoExposureResponse200 | GetFlatsAutoExposureResponse400 | UnknownError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    count: int,
    brightness: float,
    min_exposure: float | Unset = UNSET,
    max_exposure: float | Unset = UNSET,
    histogram_mean: float | Unset = UNSET,
    mean_tolerance: float | Unset = UNSET,
    filter_id: int | Unset = UNSET,
    binning: str | Unset = UNSET,
    gain: int | Unset = UNSET,
    offset: int | Unset = UNSET,
    keep_closed: bool | Unset = UNSET,
) -> Response[GetFlatsAutoExposureResponse200 | GetFlatsAutoExposureResponse400 | UnknownError]:
    """Auto Exposure Flats

     Start capturing auto exposure flats. This requires the camera to be connected. NINA will pick the
    best exposure time for a fixed flat panel brightness. Any omitted parameter will default to the
    instruction default.

    Args:
        count (int):
        brightness (float):
        min_exposure (float | Unset):
        max_exposure (float | Unset):
        histogram_mean (float | Unset):
        mean_tolerance (float | Unset):
        filter_id (int | Unset):
        binning (str | Unset):
        gain (int | Unset):
        offset (int | Unset):
        keep_closed (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetFlatsAutoExposureResponse200 | GetFlatsAutoExposureResponse400 | UnknownError]
    """

    kwargs = _get_kwargs(
        count=count,
        brightness=brightness,
        min_exposure=min_exposure,
        max_exposure=max_exposure,
        histogram_mean=histogram_mean,
        mean_tolerance=mean_tolerance,
        filter_id=filter_id,
        binning=binning,
        gain=gain,
        offset=offset,
        keep_closed=keep_closed,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    count: int,
    brightness: float,
    min_exposure: float | Unset = UNSET,
    max_exposure: float | Unset = UNSET,
    histogram_mean: float | Unset = UNSET,
    mean_tolerance: float | Unset = UNSET,
    filter_id: int | Unset = UNSET,
    binning: str | Unset = UNSET,
    gain: int | Unset = UNSET,
    offset: int | Unset = UNSET,
    keep_closed: bool | Unset = UNSET,
) -> GetFlatsAutoExposureResponse200 | GetFlatsAutoExposureResponse400 | UnknownError | None:
    """Auto Exposure Flats

     Start capturing auto exposure flats. This requires the camera to be connected. NINA will pick the
    best exposure time for a fixed flat panel brightness. Any omitted parameter will default to the
    instruction default.

    Args:
        count (int):
        brightness (float):
        min_exposure (float | Unset):
        max_exposure (float | Unset):
        histogram_mean (float | Unset):
        mean_tolerance (float | Unset):
        filter_id (int | Unset):
        binning (str | Unset):
        gain (int | Unset):
        offset (int | Unset):
        keep_closed (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetFlatsAutoExposureResponse200 | GetFlatsAutoExposureResponse400 | UnknownError
    """

    return sync_detailed(
        client=client,
        count=count,
        brightness=brightness,
        min_exposure=min_exposure,
        max_exposure=max_exposure,
        histogram_mean=histogram_mean,
        mean_tolerance=mean_tolerance,
        filter_id=filter_id,
        binning=binning,
        gain=gain,
        offset=offset,
        keep_closed=keep_closed,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    count: int,
    brightness: float,
    min_exposure: float | Unset = UNSET,
    max_exposure: float | Unset = UNSET,
    histogram_mean: float | Unset = UNSET,
    mean_tolerance: float | Unset = UNSET,
    filter_id: int | Unset = UNSET,
    binning: str | Unset = UNSET,
    gain: int | Unset = UNSET,
    offset: int | Unset = UNSET,
    keep_closed: bool | Unset = UNSET,
) -> Response[GetFlatsAutoExposureResponse200 | GetFlatsAutoExposureResponse400 | UnknownError]:
    """Auto Exposure Flats

     Start capturing auto exposure flats. This requires the camera to be connected. NINA will pick the
    best exposure time for a fixed flat panel brightness. Any omitted parameter will default to the
    instruction default.

    Args:
        count (int):
        brightness (float):
        min_exposure (float | Unset):
        max_exposure (float | Unset):
        histogram_mean (float | Unset):
        mean_tolerance (float | Unset):
        filter_id (int | Unset):
        binning (str | Unset):
        gain (int | Unset):
        offset (int | Unset):
        keep_closed (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetFlatsAutoExposureResponse200 | GetFlatsAutoExposureResponse400 | UnknownError]
    """

    kwargs = _get_kwargs(
        count=count,
        brightness=brightness,
        min_exposure=min_exposure,
        max_exposure=max_exposure,
        histogram_mean=histogram_mean,
        mean_tolerance=mean_tolerance,
        filter_id=filter_id,
        binning=binning,
        gain=gain,
        offset=offset,
        keep_closed=keep_closed,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    count: int,
    brightness: float,
    min_exposure: float | Unset = UNSET,
    max_exposure: float | Unset = UNSET,
    histogram_mean: float | Unset = UNSET,
    mean_tolerance: float | Unset = UNSET,
    filter_id: int | Unset = UNSET,
    binning: str | Unset = UNSET,
    gain: int | Unset = UNSET,
    offset: int | Unset = UNSET,
    keep_closed: bool | Unset = UNSET,
) -> GetFlatsAutoExposureResponse200 | GetFlatsAutoExposureResponse400 | UnknownError | None:
    """Auto Exposure Flats

     Start capturing auto exposure flats. This requires the camera to be connected. NINA will pick the
    best exposure time for a fixed flat panel brightness. Any omitted parameter will default to the
    instruction default.

    Args:
        count (int):
        brightness (float):
        min_exposure (float | Unset):
        max_exposure (float | Unset):
        histogram_mean (float | Unset):
        mean_tolerance (float | Unset):
        filter_id (int | Unset):
        binning (str | Unset):
        gain (int | Unset):
        offset (int | Unset):
        keep_closed (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetFlatsAutoExposureResponse200 | GetFlatsAutoExposureResponse400 | UnknownError
    """

    return (
        await asyncio_detailed(
            client=client,
            count=count,
            brightness=brightness,
            min_exposure=min_exposure,
            max_exposure=max_exposure,
            histogram_mean=histogram_mean,
            mean_tolerance=mean_tolerance,
            filter_id=filter_id,
            binning=binning,
            gain=gain,
            offset=offset,
            keep_closed=keep_closed,
        )
    ).parsed
