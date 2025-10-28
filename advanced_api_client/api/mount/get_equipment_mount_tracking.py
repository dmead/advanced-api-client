from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_equipment_mount_tracking_response_200 import GetEquipmentMountTrackingResponse200
from ...models.get_equipment_mount_tracking_response_409 import GetEquipmentMountTrackingResponse409
from ...models.unknown_error import UnknownError
from ...types import UNSET, Response


def _get_kwargs(
    *,
    mode: int,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["mode"] = mode

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/equipment/mount/tracking",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetEquipmentMountTrackingResponse200 | GetEquipmentMountTrackingResponse409 | UnknownError | None:
    if response.status_code == 200:
        response_200 = GetEquipmentMountTrackingResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 409:
        response_409 = GetEquipmentMountTrackingResponse409.from_dict(response.json())

        return response_409

    if response.status_code == 500:
        response_500 = UnknownError.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[GetEquipmentMountTrackingResponse200 | GetEquipmentMountTrackingResponse409 | UnknownError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    mode: int,
) -> Response[GetEquipmentMountTrackingResponse200 | GetEquipmentMountTrackingResponse409 | UnknownError]:
    """Tracking Mode

     Set tracking mode

    Args:
        mode (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetEquipmentMountTrackingResponse200 | GetEquipmentMountTrackingResponse409 | UnknownError]
    """

    kwargs = _get_kwargs(
        mode=mode,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    mode: int,
) -> GetEquipmentMountTrackingResponse200 | GetEquipmentMountTrackingResponse409 | UnknownError | None:
    """Tracking Mode

     Set tracking mode

    Args:
        mode (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetEquipmentMountTrackingResponse200 | GetEquipmentMountTrackingResponse409 | UnknownError
    """

    return sync_detailed(
        client=client,
        mode=mode,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    mode: int,
) -> Response[GetEquipmentMountTrackingResponse200 | GetEquipmentMountTrackingResponse409 | UnknownError]:
    """Tracking Mode

     Set tracking mode

    Args:
        mode (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetEquipmentMountTrackingResponse200 | GetEquipmentMountTrackingResponse409 | UnknownError]
    """

    kwargs = _get_kwargs(
        mode=mode,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    mode: int,
) -> GetEquipmentMountTrackingResponse200 | GetEquipmentMountTrackingResponse409 | UnknownError | None:
    """Tracking Mode

     Set tracking mode

    Args:
        mode (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetEquipmentMountTrackingResponse200 | GetEquipmentMountTrackingResponse409 | UnknownError
    """

    return (
        await asyncio_detailed(
            client=client,
            mode=mode,
        )
    ).parsed
