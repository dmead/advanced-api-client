from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_equipment_camera_abort_exposure_response_200 import GetEquipmentCameraAbortExposureResponse200
from ...models.get_equipment_camera_abort_exposure_response_409 import GetEquipmentCameraAbortExposureResponse409
from ...models.unknown_error import UnknownError
from ...types import Response


def _get_kwargs() -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/equipment/camera/abort-exposure",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetEquipmentCameraAbortExposureResponse200 | GetEquipmentCameraAbortExposureResponse409 | UnknownError | None:
    if response.status_code == 200:
        response_200 = GetEquipmentCameraAbortExposureResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 409:
        response_409 = GetEquipmentCameraAbortExposureResponse409.from_dict(response.json())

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
) -> Response[GetEquipmentCameraAbortExposureResponse200 | GetEquipmentCameraAbortExposureResponse409 | UnknownError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[GetEquipmentCameraAbortExposureResponse200 | GetEquipmentCameraAbortExposureResponse409 | UnknownError]:
    """Exposure Abort

     This endpoint aborts the current exposure.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetEquipmentCameraAbortExposureResponse200 | GetEquipmentCameraAbortExposureResponse409 | UnknownError]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> GetEquipmentCameraAbortExposureResponse200 | GetEquipmentCameraAbortExposureResponse409 | UnknownError | None:
    """Exposure Abort

     This endpoint aborts the current exposure.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetEquipmentCameraAbortExposureResponse200 | GetEquipmentCameraAbortExposureResponse409 | UnknownError
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[GetEquipmentCameraAbortExposureResponse200 | GetEquipmentCameraAbortExposureResponse409 | UnknownError]:
    """Exposure Abort

     This endpoint aborts the current exposure.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetEquipmentCameraAbortExposureResponse200 | GetEquipmentCameraAbortExposureResponse409 | UnknownError]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> GetEquipmentCameraAbortExposureResponse200 | GetEquipmentCameraAbortExposureResponse409 | UnknownError | None:
    """Exposure Abort

     This endpoint aborts the current exposure.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetEquipmentCameraAbortExposureResponse200 | GetEquipmentCameraAbortExposureResponse409 | UnknownError
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
