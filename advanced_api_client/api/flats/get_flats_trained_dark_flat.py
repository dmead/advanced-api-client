from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_flats_trained_dark_flat_response_200 import GetFlatsTrainedDarkFlatResponse200
from ...models.get_flats_trained_dark_flat_response_400 import GetFlatsTrainedDarkFlatResponse400
from ...models.unknown_error import UnknownError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    count: int,
    filter_id: int | Unset = UNSET,
    binning: str | Unset = UNSET,
    gain: int | Unset = UNSET,
    offset: int | Unset = UNSET,
    keep_closed: bool | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["count"] = count

    params["filterId"] = filter_id

    params["binning"] = binning

    params["gain"] = gain

    params["offset"] = offset

    params["keepClosed"] = keep_closed

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/flats/trained-dark-flat",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetFlatsTrainedDarkFlatResponse200 | GetFlatsTrainedDarkFlatResponse400 | UnknownError | None:
    if response.status_code == 200:
        response_200 = GetFlatsTrainedDarkFlatResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = GetFlatsTrainedDarkFlatResponse400.from_dict(response.json())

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
) -> Response[GetFlatsTrainedDarkFlatResponse200 | GetFlatsTrainedDarkFlatResponse400 | UnknownError]:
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
    filter_id: int | Unset = UNSET,
    binning: str | Unset = UNSET,
    gain: int | Unset = UNSET,
    offset: int | Unset = UNSET,
    keep_closed: bool | Unset = UNSET,
) -> Response[GetFlatsTrainedDarkFlatResponse200 | GetFlatsTrainedDarkFlatResponse400 | UnknownError]:
    """Trained Darkflats

     Start capturing darkflats based on previous training in NINA. This requires the camera to be
    connected. Any omitted parameter will default to the instruction default.

    Args:
        count (int):
        filter_id (int | Unset):
        binning (str | Unset):
        gain (int | Unset):
        offset (int | Unset):
        keep_closed (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetFlatsTrainedDarkFlatResponse200 | GetFlatsTrainedDarkFlatResponse400 | UnknownError]
    """

    kwargs = _get_kwargs(
        count=count,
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
    filter_id: int | Unset = UNSET,
    binning: str | Unset = UNSET,
    gain: int | Unset = UNSET,
    offset: int | Unset = UNSET,
    keep_closed: bool | Unset = UNSET,
) -> GetFlatsTrainedDarkFlatResponse200 | GetFlatsTrainedDarkFlatResponse400 | UnknownError | None:
    """Trained Darkflats

     Start capturing darkflats based on previous training in NINA. This requires the camera to be
    connected. Any omitted parameter will default to the instruction default.

    Args:
        count (int):
        filter_id (int | Unset):
        binning (str | Unset):
        gain (int | Unset):
        offset (int | Unset):
        keep_closed (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetFlatsTrainedDarkFlatResponse200 | GetFlatsTrainedDarkFlatResponse400 | UnknownError
    """

    return sync_detailed(
        client=client,
        count=count,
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
    filter_id: int | Unset = UNSET,
    binning: str | Unset = UNSET,
    gain: int | Unset = UNSET,
    offset: int | Unset = UNSET,
    keep_closed: bool | Unset = UNSET,
) -> Response[GetFlatsTrainedDarkFlatResponse200 | GetFlatsTrainedDarkFlatResponse400 | UnknownError]:
    """Trained Darkflats

     Start capturing darkflats based on previous training in NINA. This requires the camera to be
    connected. Any omitted parameter will default to the instruction default.

    Args:
        count (int):
        filter_id (int | Unset):
        binning (str | Unset):
        gain (int | Unset):
        offset (int | Unset):
        keep_closed (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetFlatsTrainedDarkFlatResponse200 | GetFlatsTrainedDarkFlatResponse400 | UnknownError]
    """

    kwargs = _get_kwargs(
        count=count,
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
    filter_id: int | Unset = UNSET,
    binning: str | Unset = UNSET,
    gain: int | Unset = UNSET,
    offset: int | Unset = UNSET,
    keep_closed: bool | Unset = UNSET,
) -> GetFlatsTrainedDarkFlatResponse200 | GetFlatsTrainedDarkFlatResponse400 | UnknownError | None:
    """Trained Darkflats

     Start capturing darkflats based on previous training in NINA. This requires the camera to be
    connected. Any omitted parameter will default to the instruction default.

    Args:
        count (int):
        filter_id (int | Unset):
        binning (str | Unset):
        gain (int | Unset):
        offset (int | Unset):
        keep_closed (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetFlatsTrainedDarkFlatResponse200 | GetFlatsTrainedDarkFlatResponse400 | UnknownError
    """

    return (
        await asyncio_detailed(
            client=client,
            count=count,
            filter_id=filter_id,
            binning=binning,
            gain=gain,
            offset=offset,
            keep_closed=keep_closed,
        )
    ).parsed
