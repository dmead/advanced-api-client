from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_sequence_load_response_200 import GetSequenceLoadResponse200
from ...models.get_sequence_load_response_400 import GetSequenceLoadResponse400
from ...models.unknown_error import UnknownError
from ...types import UNSET, Response


def _get_kwargs(
    *,
    sequence_name: str,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["sequenceName"] = sequence_name

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/sequence/load",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetSequenceLoadResponse200 | GetSequenceLoadResponse400 | UnknownError | None:
    if response.status_code == 200:
        response_200 = GetSequenceLoadResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = GetSequenceLoadResponse400.from_dict(response.json())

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
) -> Response[GetSequenceLoadResponse200 | GetSequenceLoadResponse400 | UnknownError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    sequence_name: str,
) -> Response[GetSequenceLoadResponse200 | GetSequenceLoadResponse400 | UnknownError]:
    """Load Sequence from file

     Loads a sequence from a file from the default sequence folders, the names can be retrieved using the
    `sequence/list-available` endpoint

    Args:
        sequence_name (str):  Example: Orion.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetSequenceLoadResponse200 | GetSequenceLoadResponse400 | UnknownError]
    """

    kwargs = _get_kwargs(
        sequence_name=sequence_name,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    sequence_name: str,
) -> GetSequenceLoadResponse200 | GetSequenceLoadResponse400 | UnknownError | None:
    """Load Sequence from file

     Loads a sequence from a file from the default sequence folders, the names can be retrieved using the
    `sequence/list-available` endpoint

    Args:
        sequence_name (str):  Example: Orion.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetSequenceLoadResponse200 | GetSequenceLoadResponse400 | UnknownError
    """

    return sync_detailed(
        client=client,
        sequence_name=sequence_name,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    sequence_name: str,
) -> Response[GetSequenceLoadResponse200 | GetSequenceLoadResponse400 | UnknownError]:
    """Load Sequence from file

     Loads a sequence from a file from the default sequence folders, the names can be retrieved using the
    `sequence/list-available` endpoint

    Args:
        sequence_name (str):  Example: Orion.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetSequenceLoadResponse200 | GetSequenceLoadResponse400 | UnknownError]
    """

    kwargs = _get_kwargs(
        sequence_name=sequence_name,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    sequence_name: str,
) -> GetSequenceLoadResponse200 | GetSequenceLoadResponse400 | UnknownError | None:
    """Load Sequence from file

     Loads a sequence from a file from the default sequence folders, the names can be retrieved using the
    `sequence/list-available` endpoint

    Args:
        sequence_name (str):  Example: Orion.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetSequenceLoadResponse200 | GetSequenceLoadResponse400 | UnknownError
    """

    return (
        await asyncio_detailed(
            client=client,
            sequence_name=sequence_name,
        )
    ).parsed
