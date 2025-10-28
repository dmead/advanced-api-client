from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_equipment_camera_set_readout_response_200 import GetEquipmentCameraSetReadoutResponse200
from ...models.get_equipment_camera_set_readout_response_400 import GetEquipmentCameraSetReadoutResponse400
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
        "url": "/equipment/camera/set-readout",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetEquipmentCameraSetReadoutResponse200 | GetEquipmentCameraSetReadoutResponse400 | UnknownError | None:
    if response.status_code == 200:
        response_200 = GetEquipmentCameraSetReadoutResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = GetEquipmentCameraSetReadoutResponse400.from_dict(response.json())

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
) -> Response[GetEquipmentCameraSetReadoutResponse200 | GetEquipmentCameraSetReadoutResponse400 | UnknownError]:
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
) -> Response[GetEquipmentCameraSetReadoutResponse200 | GetEquipmentCameraSetReadoutResponse400 | UnknownError]:
    """Set readout mode

     This endpoint sets the readout mode of the camera.

    Args:
        mode (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetEquipmentCameraSetReadoutResponse200 | GetEquipmentCameraSetReadoutResponse400 | UnknownError]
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
) -> GetEquipmentCameraSetReadoutResponse200 | GetEquipmentCameraSetReadoutResponse400 | UnknownError | None:
    """Set readout mode

     This endpoint sets the readout mode of the camera.

    Args:
        mode (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetEquipmentCameraSetReadoutResponse200 | GetEquipmentCameraSetReadoutResponse400 | UnknownError
    """

    return sync_detailed(
        client=client,
        mode=mode,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    mode: int,
) -> Response[GetEquipmentCameraSetReadoutResponse200 | GetEquipmentCameraSetReadoutResponse400 | UnknownError]:
    """Set readout mode

     This endpoint sets the readout mode of the camera.

    Args:
        mode (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetEquipmentCameraSetReadoutResponse200 | GetEquipmentCameraSetReadoutResponse400 | UnknownError]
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
) -> GetEquipmentCameraSetReadoutResponse200 | GetEquipmentCameraSetReadoutResponse400 | UnknownError | None:
    """Set readout mode

     This endpoint sets the readout mode of the camera.

    Args:
        mode (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetEquipmentCameraSetReadoutResponse200 | GetEquipmentCameraSetReadoutResponse400 | UnknownError
    """

    return (
        await asyncio_detailed(
            client=client,
            mode=mode,
        )
    ).parsed
