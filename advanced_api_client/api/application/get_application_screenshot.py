from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_application_screenshot_response_200 import GetApplicationScreenshotResponse200
from ...models.unknown_error import UnknownError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    resize: bool | Unset = UNSET,
    quality: int | Unset = UNSET,
    size: str | Unset = UNSET,
    scale: float | Unset = UNSET,
    stream: bool | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["resize"] = resize

    params["quality"] = quality

    params["size"] = size

    params["scale"] = scale

    params["stream"] = stream

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/application/screenshot",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetApplicationScreenshotResponse200 | UnknownError | None:
    if response.status_code == 200:
        response_200 = GetApplicationScreenshotResponse200.from_dict(response.json())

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
) -> Response[GetApplicationScreenshotResponse200 | UnknownError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    resize: bool | Unset = UNSET,
    quality: int | Unset = UNSET,
    size: str | Unset = UNSET,
    scale: float | Unset = UNSET,
    stream: bool | Unset = UNSET,
) -> Response[GetApplicationScreenshotResponse200 | UnknownError]:
    """Screenshot

     Takes a screenshot

    Args:
        resize (bool | Unset):
        quality (int | Unset):
        size (str | Unset):
        scale (float | Unset):
        stream (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetApplicationScreenshotResponse200 | UnknownError]
    """

    kwargs = _get_kwargs(
        resize=resize,
        quality=quality,
        size=size,
        scale=scale,
        stream=stream,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    resize: bool | Unset = UNSET,
    quality: int | Unset = UNSET,
    size: str | Unset = UNSET,
    scale: float | Unset = UNSET,
    stream: bool | Unset = UNSET,
) -> GetApplicationScreenshotResponse200 | UnknownError | None:
    """Screenshot

     Takes a screenshot

    Args:
        resize (bool | Unset):
        quality (int | Unset):
        size (str | Unset):
        scale (float | Unset):
        stream (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetApplicationScreenshotResponse200 | UnknownError
    """

    return sync_detailed(
        client=client,
        resize=resize,
        quality=quality,
        size=size,
        scale=scale,
        stream=stream,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    resize: bool | Unset = UNSET,
    quality: int | Unset = UNSET,
    size: str | Unset = UNSET,
    scale: float | Unset = UNSET,
    stream: bool | Unset = UNSET,
) -> Response[GetApplicationScreenshotResponse200 | UnknownError]:
    """Screenshot

     Takes a screenshot

    Args:
        resize (bool | Unset):
        quality (int | Unset):
        size (str | Unset):
        scale (float | Unset):
        stream (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetApplicationScreenshotResponse200 | UnknownError]
    """

    kwargs = _get_kwargs(
        resize=resize,
        quality=quality,
        size=size,
        scale=scale,
        stream=stream,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    resize: bool | Unset = UNSET,
    quality: int | Unset = UNSET,
    size: str | Unset = UNSET,
    scale: float | Unset = UNSET,
    stream: bool | Unset = UNSET,
) -> GetApplicationScreenshotResponse200 | UnknownError | None:
    """Screenshot

     Takes a screenshot

    Args:
        resize (bool | Unset):
        quality (int | Unset):
        size (str | Unset):
        scale (float | Unset):
        stream (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetApplicationScreenshotResponse200 | UnknownError
    """

    return (
        await asyncio_detailed(
            client=client,
            resize=resize,
            quality=quality,
            size=size,
            scale=scale,
            stream=stream,
        )
    ).parsed
