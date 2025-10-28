from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_livestack_image_target_filter_response_200 import GetLivestackImageTargetFilterResponse200
from ...models.unknown_error import UnknownError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    target: str,
    filter_: str,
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
        "url": f"/livestack/image/{target}/{filter_}",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetLivestackImageTargetFilterResponse200 | UnknownError | None:
    if response.status_code == 200:
        response_200 = GetLivestackImageTargetFilterResponse200.from_dict(response.json())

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
) -> Response[GetLivestackImageTargetFilterResponse200 | UnknownError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    target: str,
    filter_: str,
    *,
    client: AuthenticatedClient | Client,
    resize: bool | Unset = UNSET,
    quality: int | Unset = UNSET,
    size: str | Unset = UNSET,
    scale: float | Unset = UNSET,
    stream: bool | Unset = UNSET,
) -> Response[GetLivestackImageTargetFilterResponse200 | UnknownError]:
    """Get Stacked Image

     Gets the stacked image from the livestack plugin for a given target and filter.

    Args:
        target (str):  Example: M31.
        filter_ (str):  Example: RGB.
        resize (bool | Unset):
        quality (int | Unset):
        size (str | Unset):
        scale (float | Unset):
        stream (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetLivestackImageTargetFilterResponse200 | UnknownError]
    """

    kwargs = _get_kwargs(
        target=target,
        filter_=filter_,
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
    target: str,
    filter_: str,
    *,
    client: AuthenticatedClient | Client,
    resize: bool | Unset = UNSET,
    quality: int | Unset = UNSET,
    size: str | Unset = UNSET,
    scale: float | Unset = UNSET,
    stream: bool | Unset = UNSET,
) -> GetLivestackImageTargetFilterResponse200 | UnknownError | None:
    """Get Stacked Image

     Gets the stacked image from the livestack plugin for a given target and filter.

    Args:
        target (str):  Example: M31.
        filter_ (str):  Example: RGB.
        resize (bool | Unset):
        quality (int | Unset):
        size (str | Unset):
        scale (float | Unset):
        stream (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetLivestackImageTargetFilterResponse200 | UnknownError
    """

    return sync_detailed(
        target=target,
        filter_=filter_,
        client=client,
        resize=resize,
        quality=quality,
        size=size,
        scale=scale,
        stream=stream,
    ).parsed


async def asyncio_detailed(
    target: str,
    filter_: str,
    *,
    client: AuthenticatedClient | Client,
    resize: bool | Unset = UNSET,
    quality: int | Unset = UNSET,
    size: str | Unset = UNSET,
    scale: float | Unset = UNSET,
    stream: bool | Unset = UNSET,
) -> Response[GetLivestackImageTargetFilterResponse200 | UnknownError]:
    """Get Stacked Image

     Gets the stacked image from the livestack plugin for a given target and filter.

    Args:
        target (str):  Example: M31.
        filter_ (str):  Example: RGB.
        resize (bool | Unset):
        quality (int | Unset):
        size (str | Unset):
        scale (float | Unset):
        stream (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetLivestackImageTargetFilterResponse200 | UnknownError]
    """

    kwargs = _get_kwargs(
        target=target,
        filter_=filter_,
        resize=resize,
        quality=quality,
        size=size,
        scale=scale,
        stream=stream,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    target: str,
    filter_: str,
    *,
    client: AuthenticatedClient | Client,
    resize: bool | Unset = UNSET,
    quality: int | Unset = UNSET,
    size: str | Unset = UNSET,
    scale: float | Unset = UNSET,
    stream: bool | Unset = UNSET,
) -> GetLivestackImageTargetFilterResponse200 | UnknownError | None:
    """Get Stacked Image

     Gets the stacked image from the livestack plugin for a given target and filter.

    Args:
        target (str):  Example: M31.
        filter_ (str):  Example: RGB.
        resize (bool | Unset):
        quality (int | Unset):
        size (str | Unset):
        scale (float | Unset):
        stream (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetLivestackImageTargetFilterResponse200 | UnknownError
    """

    return (
        await asyncio_detailed(
            target=target,
            filter_=filter_,
            client=client,
            resize=resize,
            quality=quality,
            size=size,
            scale=scale,
            stream=stream,
        )
    ).parsed
