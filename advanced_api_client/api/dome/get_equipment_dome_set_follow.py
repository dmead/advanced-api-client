from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_equipment_dome_set_follow_response_200 import GetEquipmentDomeSetFollowResponse200
from ...models.get_equipment_dome_set_follow_response_409 import GetEquipmentDomeSetFollowResponse409
from ...models.unknown_error import UnknownError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    enabled: bool | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["enabled"] = enabled

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/equipment/dome/set-follow",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetEquipmentDomeSetFollowResponse200 | GetEquipmentDomeSetFollowResponse409 | UnknownError | None:
    if response.status_code == 200:
        response_200 = GetEquipmentDomeSetFollowResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 409:
        response_409 = GetEquipmentDomeSetFollowResponse409.from_dict(response.json())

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
) -> Response[GetEquipmentDomeSetFollowResponse200 | GetEquipmentDomeSetFollowResponse409 | UnknownError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    enabled: bool | Unset = UNSET,
) -> Response[GetEquipmentDomeSetFollowResponse200 | GetEquipmentDomeSetFollowResponse409 | UnknownError]:
    """Set Dome Follow

     Start or stop the dome to follow the telescope

    Args:
        enabled (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetEquipmentDomeSetFollowResponse200 | GetEquipmentDomeSetFollowResponse409 | UnknownError]
    """

    kwargs = _get_kwargs(
        enabled=enabled,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    enabled: bool | Unset = UNSET,
) -> GetEquipmentDomeSetFollowResponse200 | GetEquipmentDomeSetFollowResponse409 | UnknownError | None:
    """Set Dome Follow

     Start or stop the dome to follow the telescope

    Args:
        enabled (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetEquipmentDomeSetFollowResponse200 | GetEquipmentDomeSetFollowResponse409 | UnknownError
    """

    return sync_detailed(
        client=client,
        enabled=enabled,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    enabled: bool | Unset = UNSET,
) -> Response[GetEquipmentDomeSetFollowResponse200 | GetEquipmentDomeSetFollowResponse409 | UnknownError]:
    """Set Dome Follow

     Start or stop the dome to follow the telescope

    Args:
        enabled (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetEquipmentDomeSetFollowResponse200 | GetEquipmentDomeSetFollowResponse409 | UnknownError]
    """

    kwargs = _get_kwargs(
        enabled=enabled,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    enabled: bool | Unset = UNSET,
) -> GetEquipmentDomeSetFollowResponse200 | GetEquipmentDomeSetFollowResponse409 | UnknownError | None:
    """Set Dome Follow

     Start or stop the dome to follow the telescope

    Args:
        enabled (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetEquipmentDomeSetFollowResponse200 | GetEquipmentDomeSetFollowResponse409 | UnknownError
    """

    return (
        await asyncio_detailed(
            client=client,
            enabled=enabled,
        )
    ).parsed
