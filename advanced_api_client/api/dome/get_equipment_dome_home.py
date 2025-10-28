from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_equipment_dome_home_response_200 import GetEquipmentDomeHomeResponse200
from ...models.get_equipment_dome_home_response_400 import GetEquipmentDomeHomeResponse400
from ...models.unknown_error import UnknownError
from ...types import Response


def _get_kwargs() -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/equipment/dome/home",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetEquipmentDomeHomeResponse200 | GetEquipmentDomeHomeResponse400 | UnknownError | None:
    if response.status_code == 200:
        response_200 = GetEquipmentDomeHomeResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = GetEquipmentDomeHomeResponse400.from_dict(response.json())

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
) -> Response[GetEquipmentDomeHomeResponse200 | GetEquipmentDomeHomeResponse400 | UnknownError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[GetEquipmentDomeHomeResponse200 | GetEquipmentDomeHomeResponse400 | UnknownError]:
    """Home

     Homes the dome

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetEquipmentDomeHomeResponse200 | GetEquipmentDomeHomeResponse400 | UnknownError]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> GetEquipmentDomeHomeResponse200 | GetEquipmentDomeHomeResponse400 | UnknownError | None:
    """Home

     Homes the dome

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetEquipmentDomeHomeResponse200 | GetEquipmentDomeHomeResponse400 | UnknownError
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[GetEquipmentDomeHomeResponse200 | GetEquipmentDomeHomeResponse400 | UnknownError]:
    """Home

     Homes the dome

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetEquipmentDomeHomeResponse200 | GetEquipmentDomeHomeResponse400 | UnknownError]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> GetEquipmentDomeHomeResponse200 | GetEquipmentDomeHomeResponse400 | UnknownError | None:
    """Home

     Homes the dome

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetEquipmentDomeHomeResponse200 | GetEquipmentDomeHomeResponse400 | UnknownError
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
