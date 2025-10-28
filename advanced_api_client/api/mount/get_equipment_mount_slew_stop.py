from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_equipment_mount_slew_stop_response_200 import GetEquipmentMountSlewStopResponse200
from ...models.get_equipment_mount_slew_stop_response_409 import GetEquipmentMountSlewStopResponse409
from ...models.unknown_error import UnknownError
from ...types import Response


def _get_kwargs() -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/equipment/mount/slew/stop",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetEquipmentMountSlewStopResponse200 | GetEquipmentMountSlewStopResponse409 | UnknownError | None:
    if response.status_code == 200:
        response_200 = GetEquipmentMountSlewStopResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 409:
        response_409 = GetEquipmentMountSlewStopResponse409.from_dict(response.json())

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
) -> Response[GetEquipmentMountSlewStopResponse200 | GetEquipmentMountSlewStopResponse409 | UnknownError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[GetEquipmentMountSlewStopResponse200 | GetEquipmentMountSlewStopResponse409 | UnknownError]:
    """Stop Slew

     Stops any slew, even if it was not started using the api. However this is mainly useful for slews
    you issued yourself, since it doesn't completely abort slew&centers started by NINA. Therefore the
    recommended use is to stop simple slews without center or rotate. With center or rotate, this may
    take a few seconds to complete.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetEquipmentMountSlewStopResponse200 | GetEquipmentMountSlewStopResponse409 | UnknownError]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> GetEquipmentMountSlewStopResponse200 | GetEquipmentMountSlewStopResponse409 | UnknownError | None:
    """Stop Slew

     Stops any slew, even if it was not started using the api. However this is mainly useful for slews
    you issued yourself, since it doesn't completely abort slew&centers started by NINA. Therefore the
    recommended use is to stop simple slews without center or rotate. With center or rotate, this may
    take a few seconds to complete.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetEquipmentMountSlewStopResponse200 | GetEquipmentMountSlewStopResponse409 | UnknownError
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[GetEquipmentMountSlewStopResponse200 | GetEquipmentMountSlewStopResponse409 | UnknownError]:
    """Stop Slew

     Stops any slew, even if it was not started using the api. However this is mainly useful for slews
    you issued yourself, since it doesn't completely abort slew&centers started by NINA. Therefore the
    recommended use is to stop simple slews without center or rotate. With center or rotate, this may
    take a few seconds to complete.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetEquipmentMountSlewStopResponse200 | GetEquipmentMountSlewStopResponse409 | UnknownError]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> GetEquipmentMountSlewStopResponse200 | GetEquipmentMountSlewStopResponse409 | UnknownError | None:
    """Stop Slew

     Stops any slew, even if it was not started using the api. However this is mainly useful for slews
    you issued yourself, since it doesn't completely abort slew&centers started by NINA. Therefore the
    recommended use is to stop simple slews without center or rotate. With center or rotate, this may
    take a few seconds to complete.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetEquipmentMountSlewStopResponse200 | GetEquipmentMountSlewStopResponse409 | UnknownError
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
