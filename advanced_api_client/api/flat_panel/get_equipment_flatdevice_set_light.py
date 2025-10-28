from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_equipment_flatdevice_set_light_response_200 import GetEquipmentFlatdeviceSetLightResponse200
from ...models.get_equipment_flatdevice_set_light_response_409 import GetEquipmentFlatdeviceSetLightResponse409
from ...models.unknown_error import UnknownError
from ...types import UNSET, Response


def _get_kwargs(
    *,
    on: bool,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["on"] = on

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/equipment/flatdevice/set-light",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetEquipmentFlatdeviceSetLightResponse200 | GetEquipmentFlatdeviceSetLightResponse409 | UnknownError | None:
    if response.status_code == 200:
        response_200 = GetEquipmentFlatdeviceSetLightResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 409:
        response_409 = GetEquipmentFlatdeviceSetLightResponse409.from_dict(response.json())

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
) -> Response[GetEquipmentFlatdeviceSetLightResponse200 | GetEquipmentFlatdeviceSetLightResponse409 | UnknownError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    on: bool,
) -> Response[GetEquipmentFlatdeviceSetLightResponse200 | GetEquipmentFlatdeviceSetLightResponse409 | UnknownError]:
    """Set Light

     Set the light on the flatdevice

    Args:
        on (bool):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetEquipmentFlatdeviceSetLightResponse200 | GetEquipmentFlatdeviceSetLightResponse409 | UnknownError]
    """

    kwargs = _get_kwargs(
        on=on,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    on: bool,
) -> GetEquipmentFlatdeviceSetLightResponse200 | GetEquipmentFlatdeviceSetLightResponse409 | UnknownError | None:
    """Set Light

     Set the light on the flatdevice

    Args:
        on (bool):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetEquipmentFlatdeviceSetLightResponse200 | GetEquipmentFlatdeviceSetLightResponse409 | UnknownError
    """

    return sync_detailed(
        client=client,
        on=on,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    on: bool,
) -> Response[GetEquipmentFlatdeviceSetLightResponse200 | GetEquipmentFlatdeviceSetLightResponse409 | UnknownError]:
    """Set Light

     Set the light on the flatdevice

    Args:
        on (bool):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetEquipmentFlatdeviceSetLightResponse200 | GetEquipmentFlatdeviceSetLightResponse409 | UnknownError]
    """

    kwargs = _get_kwargs(
        on=on,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    on: bool,
) -> GetEquipmentFlatdeviceSetLightResponse200 | GetEquipmentFlatdeviceSetLightResponse409 | UnknownError | None:
    """Set Light

     Set the light on the flatdevice

    Args:
        on (bool):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetEquipmentFlatdeviceSetLightResponse200 | GetEquipmentFlatdeviceSetLightResponse409 | UnknownError
    """

    return (
        await asyncio_detailed(
            client=client,
            on=on,
        )
    ).parsed
