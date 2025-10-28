from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_equipment_mount_sync_response_200 import GetEquipmentMountSyncResponse200
from ...models.get_equipment_mount_sync_response_400 import GetEquipmentMountSyncResponse400
from ...models.unknown_error import UnknownError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    ra: float | Unset = UNSET,
    dec: float | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["ra"] = ra

    params["dec"] = dec

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/equipment/mount/sync",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetEquipmentMountSyncResponse200 | GetEquipmentMountSyncResponse400 | UnknownError | None:
    if response.status_code == 200:
        response_200 = GetEquipmentMountSyncResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = GetEquipmentMountSyncResponse400.from_dict(response.json())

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
) -> Response[GetEquipmentMountSyncResponse200 | GetEquipmentMountSyncResponse400 | UnknownError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    ra: float | Unset = UNSET,
    dec: float | Unset = UNSET,
) -> Response[GetEquipmentMountSyncResponse200 | GetEquipmentMountSyncResponse400 | UnknownError]:
    """Sync

     Sync the scope, either by manually supplying the coordinates or by solving and syncing. If the
    coordinates are omitted, a platesolve will be performed.

    Args:
        ra (float | Unset):
        dec (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetEquipmentMountSyncResponse200 | GetEquipmentMountSyncResponse400 | UnknownError]
    """

    kwargs = _get_kwargs(
        ra=ra,
        dec=dec,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    ra: float | Unset = UNSET,
    dec: float | Unset = UNSET,
) -> GetEquipmentMountSyncResponse200 | GetEquipmentMountSyncResponse400 | UnknownError | None:
    """Sync

     Sync the scope, either by manually supplying the coordinates or by solving and syncing. If the
    coordinates are omitted, a platesolve will be performed.

    Args:
        ra (float | Unset):
        dec (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetEquipmentMountSyncResponse200 | GetEquipmentMountSyncResponse400 | UnknownError
    """

    return sync_detailed(
        client=client,
        ra=ra,
        dec=dec,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    ra: float | Unset = UNSET,
    dec: float | Unset = UNSET,
) -> Response[GetEquipmentMountSyncResponse200 | GetEquipmentMountSyncResponse400 | UnknownError]:
    """Sync

     Sync the scope, either by manually supplying the coordinates or by solving and syncing. If the
    coordinates are omitted, a platesolve will be performed.

    Args:
        ra (float | Unset):
        dec (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetEquipmentMountSyncResponse200 | GetEquipmentMountSyncResponse400 | UnknownError]
    """

    kwargs = _get_kwargs(
        ra=ra,
        dec=dec,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    ra: float | Unset = UNSET,
    dec: float | Unset = UNSET,
) -> GetEquipmentMountSyncResponse200 | GetEquipmentMountSyncResponse400 | UnknownError | None:
    """Sync

     Sync the scope, either by manually supplying the coordinates or by solving and syncing. If the
    coordinates are omitted, a platesolve will be performed.

    Args:
        ra (float | Unset):
        dec (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetEquipmentMountSyncResponse200 | GetEquipmentMountSyncResponse400 | UnknownError
    """

    return (
        await asyncio_detailed(
            client=client,
            ra=ra,
            dec=dec,
        )
    ).parsed
