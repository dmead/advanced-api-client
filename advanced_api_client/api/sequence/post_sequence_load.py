from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.post_sequence_load_response_200 import PostSequenceLoadResponse200
from ...models.post_sequence_load_response_400 import PostSequenceLoadResponse400
from ...models.unknown_error import UnknownError
from ...types import Response


def _get_kwargs() -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/sequence/load",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> PostSequenceLoadResponse200 | PostSequenceLoadResponse400 | UnknownError | None:
    if response.status_code == 200:
        response_200 = PostSequenceLoadResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = PostSequenceLoadResponse400.from_dict(response.json())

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
) -> Response[PostSequenceLoadResponse200 | PostSequenceLoadResponse400 | UnknownError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[PostSequenceLoadResponse200 | PostSequenceLoadResponse400 | UnknownError]:
    """Load Sequence from JSON

     Loads a sequence from a JSON supplied by the client in the request body

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PostSequenceLoadResponse200 | PostSequenceLoadResponse400 | UnknownError]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> PostSequenceLoadResponse200 | PostSequenceLoadResponse400 | UnknownError | None:
    """Load Sequence from JSON

     Loads a sequence from a JSON supplied by the client in the request body

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PostSequenceLoadResponse200 | PostSequenceLoadResponse400 | UnknownError
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[PostSequenceLoadResponse200 | PostSequenceLoadResponse400 | UnknownError]:
    """Load Sequence from JSON

     Loads a sequence from a JSON supplied by the client in the request body

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PostSequenceLoadResponse200 | PostSequenceLoadResponse400 | UnknownError]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> PostSequenceLoadResponse200 | PostSequenceLoadResponse400 | UnknownError | None:
    """Load Sequence from JSON

     Loads a sequence from a JSON supplied by the client in the request body

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PostSequenceLoadResponse200 | PostSequenceLoadResponse400 | UnknownError
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
