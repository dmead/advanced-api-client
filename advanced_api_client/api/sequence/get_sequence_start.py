from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_sequence_start_response_200 import GetSequenceStartResponse200
from ...models.get_sequence_start_response_409 import GetSequenceStartResponse409
from ...models.unknown_error import UnknownError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    skip_validation: bool | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["skipValidation"] = skip_validation

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/sequence/start",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetSequenceStartResponse200 | GetSequenceStartResponse409 | UnknownError | None:
    if response.status_code == 200:
        response_200 = GetSequenceStartResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 409:
        response_409 = GetSequenceStartResponse409.from_dict(response.json())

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
) -> Response[GetSequenceStartResponse200 | GetSequenceStartResponse409 | UnknownError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    skip_validation: bool | Unset = UNSET,
) -> Response[GetSequenceStartResponse200 | GetSequenceStartResponse409 | UnknownError]:
    """Start

     Start Advanced Sequence.

    Args:
        skip_validation (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetSequenceStartResponse200 | GetSequenceStartResponse409 | UnknownError]
    """

    kwargs = _get_kwargs(
        skip_validation=skip_validation,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    skip_validation: bool | Unset = UNSET,
) -> GetSequenceStartResponse200 | GetSequenceStartResponse409 | UnknownError | None:
    """Start

     Start Advanced Sequence.

    Args:
        skip_validation (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetSequenceStartResponse200 | GetSequenceStartResponse409 | UnknownError
    """

    return sync_detailed(
        client=client,
        skip_validation=skip_validation,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    skip_validation: bool | Unset = UNSET,
) -> Response[GetSequenceStartResponse200 | GetSequenceStartResponse409 | UnknownError]:
    """Start

     Start Advanced Sequence.

    Args:
        skip_validation (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetSequenceStartResponse200 | GetSequenceStartResponse409 | UnknownError]
    """

    kwargs = _get_kwargs(
        skip_validation=skip_validation,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    skip_validation: bool | Unset = UNSET,
) -> GetSequenceStartResponse200 | GetSequenceStartResponse409 | UnknownError | None:
    """Start

     Start Advanced Sequence.

    Args:
        skip_validation (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetSequenceStartResponse200 | GetSequenceStartResponse409 | UnknownError
    """

    return (
        await asyncio_detailed(
            client=client,
            skip_validation=skip_validation,
        )
    ).parsed
