from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_equipment_mount_slew_response_200 import GetEquipmentMountSlewResponse200
from ...models.get_equipment_mount_slew_response_409 import GetEquipmentMountSlewResponse409
from ...models.unknown_error import UnknownError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    ra: float,
    dec: float,
    wait_for_result: bool | Unset = UNSET,
    center: bool | Unset = UNSET,
    rotate: bool | Unset = UNSET,
    rotation_angle: float | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["ra"] = ra

    params["dec"] = dec

    params["waitForResult"] = wait_for_result

    params["center"] = center

    params["rotate"] = rotate

    params["rotationAngle"] = rotation_angle

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/equipment/mount/slew",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetEquipmentMountSlewResponse200 | GetEquipmentMountSlewResponse409 | UnknownError | None:
    if response.status_code == 200:
        response_200 = GetEquipmentMountSlewResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 409:
        response_409 = GetEquipmentMountSlewResponse409.from_dict(response.json())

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
) -> Response[GetEquipmentMountSlewResponse200 | GetEquipmentMountSlewResponse409 | UnknownError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    ra: float,
    dec: float,
    wait_for_result: bool | Unset = UNSET,
    center: bool | Unset = UNSET,
    rotate: bool | Unset = UNSET,
    rotation_angle: float | Unset = UNSET,
) -> Response[GetEquipmentMountSlewResponse200 | GetEquipmentMountSlewResponse409 | UnknownError]:
    """Slew

     Performs a slew to the provided coordinates

    Args:
        ra (float):
        dec (float):
        wait_for_result (bool | Unset):
        center (bool | Unset):
        rotate (bool | Unset):
        rotation_angle (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetEquipmentMountSlewResponse200 | GetEquipmentMountSlewResponse409 | UnknownError]
    """

    kwargs = _get_kwargs(
        ra=ra,
        dec=dec,
        wait_for_result=wait_for_result,
        center=center,
        rotate=rotate,
        rotation_angle=rotation_angle,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    ra: float,
    dec: float,
    wait_for_result: bool | Unset = UNSET,
    center: bool | Unset = UNSET,
    rotate: bool | Unset = UNSET,
    rotation_angle: float | Unset = UNSET,
) -> GetEquipmentMountSlewResponse200 | GetEquipmentMountSlewResponse409 | UnknownError | None:
    """Slew

     Performs a slew to the provided coordinates

    Args:
        ra (float):
        dec (float):
        wait_for_result (bool | Unset):
        center (bool | Unset):
        rotate (bool | Unset):
        rotation_angle (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetEquipmentMountSlewResponse200 | GetEquipmentMountSlewResponse409 | UnknownError
    """

    return sync_detailed(
        client=client,
        ra=ra,
        dec=dec,
        wait_for_result=wait_for_result,
        center=center,
        rotate=rotate,
        rotation_angle=rotation_angle,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    ra: float,
    dec: float,
    wait_for_result: bool | Unset = UNSET,
    center: bool | Unset = UNSET,
    rotate: bool | Unset = UNSET,
    rotation_angle: float | Unset = UNSET,
) -> Response[GetEquipmentMountSlewResponse200 | GetEquipmentMountSlewResponse409 | UnknownError]:
    """Slew

     Performs a slew to the provided coordinates

    Args:
        ra (float):
        dec (float):
        wait_for_result (bool | Unset):
        center (bool | Unset):
        rotate (bool | Unset):
        rotation_angle (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetEquipmentMountSlewResponse200 | GetEquipmentMountSlewResponse409 | UnknownError]
    """

    kwargs = _get_kwargs(
        ra=ra,
        dec=dec,
        wait_for_result=wait_for_result,
        center=center,
        rotate=rotate,
        rotation_angle=rotation_angle,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    ra: float,
    dec: float,
    wait_for_result: bool | Unset = UNSET,
    center: bool | Unset = UNSET,
    rotate: bool | Unset = UNSET,
    rotation_angle: float | Unset = UNSET,
) -> GetEquipmentMountSlewResponse200 | GetEquipmentMountSlewResponse409 | UnknownError | None:
    """Slew

     Performs a slew to the provided coordinates

    Args:
        ra (float):
        dec (float):
        wait_for_result (bool | Unset):
        center (bool | Unset):
        rotate (bool | Unset):
        rotation_angle (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetEquipmentMountSlewResponse200 | GetEquipmentMountSlewResponse409 | UnknownError
    """

    return (
        await asyncio_detailed(
            client=client,
            ra=ra,
            dec=dec,
            wait_for_result=wait_for_result,
            center=center,
            rotate=rotate,
            rotation_angle=rotation_angle,
        )
    ).parsed
