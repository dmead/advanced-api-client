from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_application_logs_level import GetApplicationLogsLevel
from ...models.get_application_logs_response_200 import GetApplicationLogsResponse200
from ...models.unknown_error import UnknownError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    line_count: int,
    level: GetApplicationLogsLevel | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["lineCount"] = line_count

    json_level: str | Unset = UNSET
    if not isinstance(level, Unset):
        json_level = level.value

    params["level"] = json_level

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/application/logs",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetApplicationLogsResponse200 | UnknownError | None:
    if response.status_code == 200:
        response_200 = GetApplicationLogsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 500:
        response_500 = UnknownError.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[GetApplicationLogsResponse200 | UnknownError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    line_count: int,
    level: GetApplicationLogsLevel | Unset = UNSET,
) -> Response[GetApplicationLogsResponse200 | UnknownError]:
    """Logs

     Get a list of the last N log entries, this will ignore the header of the file. The endpoint is
    limited by the log level set in NINA

    Args:
        line_count (int):
        level (GetApplicationLogsLevel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetApplicationLogsResponse200 | UnknownError]
    """

    kwargs = _get_kwargs(
        line_count=line_count,
        level=level,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    line_count: int,
    level: GetApplicationLogsLevel | Unset = UNSET,
) -> GetApplicationLogsResponse200 | UnknownError | None:
    """Logs

     Get a list of the last N log entries, this will ignore the header of the file. The endpoint is
    limited by the log level set in NINA

    Args:
        line_count (int):
        level (GetApplicationLogsLevel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetApplicationLogsResponse200 | UnknownError
    """

    return sync_detailed(
        client=client,
        line_count=line_count,
        level=level,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    line_count: int,
    level: GetApplicationLogsLevel | Unset = UNSET,
) -> Response[GetApplicationLogsResponse200 | UnknownError]:
    """Logs

     Get a list of the last N log entries, this will ignore the header of the file. The endpoint is
    limited by the log level set in NINA

    Args:
        line_count (int):
        level (GetApplicationLogsLevel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetApplicationLogsResponse200 | UnknownError]
    """

    kwargs = _get_kwargs(
        line_count=line_count,
        level=level,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    line_count: int,
    level: GetApplicationLogsLevel | Unset = UNSET,
) -> GetApplicationLogsResponse200 | UnknownError | None:
    """Logs

     Get a list of the last N log entries, this will ignore the header of the file. The endpoint is
    limited by the log level set in NINA

    Args:
        line_count (int):
        level (GetApplicationLogsLevel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetApplicationLogsResponse200 | UnknownError
    """

    return (
        await asyncio_detailed(
            client=client,
            line_count=line_count,
            level=level,
        )
    ).parsed
