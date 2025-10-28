from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_equipment_camera_cool_response_200 import GetEquipmentCameraCoolResponse200
from ...models.get_equipment_camera_cool_response_409 import GetEquipmentCameraCoolResponse409
from ...models.unknown_error import UnknownError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    temperature: float,
    minutes: float,
    cancel: bool | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["temperature"] = temperature

    params["minutes"] = minutes

    params["cancel"] = cancel

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/equipment/camera/cool",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetEquipmentCameraCoolResponse200 | GetEquipmentCameraCoolResponse409 | UnknownError | None:
    if response.status_code == 200:
        response_200 = GetEquipmentCameraCoolResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 409:
        response_409 = GetEquipmentCameraCoolResponse409.from_dict(response.json())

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
) -> Response[GetEquipmentCameraCoolResponse200 | GetEquipmentCameraCoolResponse409 | UnknownError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    temperature: float,
    minutes: float,
    cancel: bool | Unset = UNSET,
) -> Response[GetEquipmentCameraCoolResponse200 | GetEquipmentCameraCoolResponse409 | UnknownError]:
    """Cooling

     This endpoint cools the camera.

    Args:
        temperature (float):
        minutes (float):
        cancel (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetEquipmentCameraCoolResponse200 | GetEquipmentCameraCoolResponse409 | UnknownError]
    """

    kwargs = _get_kwargs(
        temperature=temperature,
        minutes=minutes,
        cancel=cancel,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    temperature: float,
    minutes: float,
    cancel: bool | Unset = UNSET,
) -> GetEquipmentCameraCoolResponse200 | GetEquipmentCameraCoolResponse409 | UnknownError | None:
    """Cooling

     This endpoint cools the camera.

    Args:
        temperature (float):
        minutes (float):
        cancel (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetEquipmentCameraCoolResponse200 | GetEquipmentCameraCoolResponse409 | UnknownError
    """

    return sync_detailed(
        client=client,
        temperature=temperature,
        minutes=minutes,
        cancel=cancel,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    temperature: float,
    minutes: float,
    cancel: bool | Unset = UNSET,
) -> Response[GetEquipmentCameraCoolResponse200 | GetEquipmentCameraCoolResponse409 | UnknownError]:
    """Cooling

     This endpoint cools the camera.

    Args:
        temperature (float):
        minutes (float):
        cancel (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetEquipmentCameraCoolResponse200 | GetEquipmentCameraCoolResponse409 | UnknownError]
    """

    kwargs = _get_kwargs(
        temperature=temperature,
        minutes=minutes,
        cancel=cancel,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    temperature: float,
    minutes: float,
    cancel: bool | Unset = UNSET,
) -> GetEquipmentCameraCoolResponse200 | GetEquipmentCameraCoolResponse409 | UnknownError | None:
    """Cooling

     This endpoint cools the camera.

    Args:
        temperature (float):
        minutes (float):
        cancel (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetEquipmentCameraCoolResponse200 | GetEquipmentCameraCoolResponse409 | UnknownError
    """

    return (
        await asyncio_detailed(
            client=client,
            temperature=temperature,
            minutes=minutes,
            cancel=cancel,
        )
    ).parsed
