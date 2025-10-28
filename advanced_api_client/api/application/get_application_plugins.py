from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_application_plugins_response_200 import GetApplicationPluginsResponse200
from ...models.unknown_error import UnknownError
from ...types import Response


def _get_kwargs() -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/application/plugins",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetApplicationPluginsResponse200 | UnknownError | None:
    if response.status_code == 200:
        response_200 = GetApplicationPluginsResponse200.from_dict(response.json())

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
) -> Response[GetApplicationPluginsResponse200 | UnknownError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[GetApplicationPluginsResponse200 | UnknownError]:
    """Plugins

     Get a list of installed plugins. This is useful for example if you want to use an integrated plugin
    like livestack or TPPA

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetApplicationPluginsResponse200 | UnknownError]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> GetApplicationPluginsResponse200 | UnknownError | None:
    """Plugins

     Get a list of installed plugins. This is useful for example if you want to use an integrated plugin
    like livestack or TPPA

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetApplicationPluginsResponse200 | UnknownError
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[GetApplicationPluginsResponse200 | UnknownError]:
    """Plugins

     Get a list of installed plugins. This is useful for example if you want to use an integrated plugin
    like livestack or TPPA

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetApplicationPluginsResponse200 | UnknownError]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> GetApplicationPluginsResponse200 | UnknownError | None:
    """Plugins

     Get a list of installed plugins. This is useful for example if you want to use an integrated plugin
    like livestack or TPPA

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetApplicationPluginsResponse200 | UnknownError
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
