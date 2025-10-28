from http import HTTPStatus
from io import BytesIO
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_prepared_image_bayer_pattern import GetPreparedImageBayerPattern
from ...models.get_prepared_image_response_400 import GetPreparedImageResponse400
from ...models.unknown_error import UnknownError
from ...types import UNSET, File, Response, Unset


def _get_kwargs(
    *,
    resize: bool | Unset = UNSET,
    quality: int | Unset = UNSET,
    size: str | Unset = UNSET,
    scale: float | Unset = UNSET,
    factor: float | Unset = UNSET,
    black_clipping: float | Unset = UNSET,
    unlinked: bool | Unset = UNSET,
    debayer: bool | Unset = UNSET,
    bayer_pattern: GetPreparedImageBayerPattern | Unset = UNSET,
    auto_prepare: bool | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["resize"] = resize

    params["quality"] = quality

    params["size"] = size

    params["scale"] = scale

    params["factor"] = factor

    params["blackClipping"] = black_clipping

    params["unlinked"] = unlinked

    params["debayer"] = debayer

    json_bayer_pattern: str | Unset = UNSET
    if not isinstance(bayer_pattern, Unset):
        json_bayer_pattern = bayer_pattern.value

    params["bayerPattern"] = json_bayer_pattern

    params["autoPrepare"] = auto_prepare

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/prepared-image",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> File | GetPreparedImageResponse400 | UnknownError | None:
    if response.status_code == 200:
        response_200 = File(payload=BytesIO(response.content))

        return response_200

    if response.status_code == 400:
        response_400 = GetPreparedImageResponse400.from_dict(response.json())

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
) -> Response[File | GetPreparedImageResponse400 | UnknownError]:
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
    factor: float | Unset = UNSET,
    black_clipping: float | Unset = UNSET,
    unlinked: bool | Unset = UNSET,
    debayer: bool | Unset = UNSET,
    bayer_pattern: GetPreparedImageBayerPattern | Unset = UNSET,
    auto_prepare: bool | Unset = UNSET,
) -> Response[File | GetPreparedImageResponse400 | UnknownError]:
    """Get Prepared Image

     Get the last prepared image. This is the image that is shown in NINA in the image dockable.

    Args:
        resize (bool | Unset):
        quality (int | Unset):
        size (str | Unset):
        scale (float | Unset):
        factor (float | Unset):
        black_clipping (float | Unset):
        unlinked (bool | Unset):
        debayer (bool | Unset):
        bayer_pattern (GetPreparedImageBayerPattern | Unset):
        auto_prepare (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[File | GetPreparedImageResponse400 | UnknownError]
    """

    kwargs = _get_kwargs(
        resize=resize,
        quality=quality,
        size=size,
        scale=scale,
        factor=factor,
        black_clipping=black_clipping,
        unlinked=unlinked,
        debayer=debayer,
        bayer_pattern=bayer_pattern,
        auto_prepare=auto_prepare,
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
    factor: float | Unset = UNSET,
    black_clipping: float | Unset = UNSET,
    unlinked: bool | Unset = UNSET,
    debayer: bool | Unset = UNSET,
    bayer_pattern: GetPreparedImageBayerPattern | Unset = UNSET,
    auto_prepare: bool | Unset = UNSET,
) -> File | GetPreparedImageResponse400 | UnknownError | None:
    """Get Prepared Image

     Get the last prepared image. This is the image that is shown in NINA in the image dockable.

    Args:
        resize (bool | Unset):
        quality (int | Unset):
        size (str | Unset):
        scale (float | Unset):
        factor (float | Unset):
        black_clipping (float | Unset):
        unlinked (bool | Unset):
        debayer (bool | Unset):
        bayer_pattern (GetPreparedImageBayerPattern | Unset):
        auto_prepare (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        File | GetPreparedImageResponse400 | UnknownError
    """

    return sync_detailed(
        client=client,
        resize=resize,
        quality=quality,
        size=size,
        scale=scale,
        factor=factor,
        black_clipping=black_clipping,
        unlinked=unlinked,
        debayer=debayer,
        bayer_pattern=bayer_pattern,
        auto_prepare=auto_prepare,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    resize: bool | Unset = UNSET,
    quality: int | Unset = UNSET,
    size: str | Unset = UNSET,
    scale: float | Unset = UNSET,
    factor: float | Unset = UNSET,
    black_clipping: float | Unset = UNSET,
    unlinked: bool | Unset = UNSET,
    debayer: bool | Unset = UNSET,
    bayer_pattern: GetPreparedImageBayerPattern | Unset = UNSET,
    auto_prepare: bool | Unset = UNSET,
) -> Response[File | GetPreparedImageResponse400 | UnknownError]:
    """Get Prepared Image

     Get the last prepared image. This is the image that is shown in NINA in the image dockable.

    Args:
        resize (bool | Unset):
        quality (int | Unset):
        size (str | Unset):
        scale (float | Unset):
        factor (float | Unset):
        black_clipping (float | Unset):
        unlinked (bool | Unset):
        debayer (bool | Unset):
        bayer_pattern (GetPreparedImageBayerPattern | Unset):
        auto_prepare (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[File | GetPreparedImageResponse400 | UnknownError]
    """

    kwargs = _get_kwargs(
        resize=resize,
        quality=quality,
        size=size,
        scale=scale,
        factor=factor,
        black_clipping=black_clipping,
        unlinked=unlinked,
        debayer=debayer,
        bayer_pattern=bayer_pattern,
        auto_prepare=auto_prepare,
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
    factor: float | Unset = UNSET,
    black_clipping: float | Unset = UNSET,
    unlinked: bool | Unset = UNSET,
    debayer: bool | Unset = UNSET,
    bayer_pattern: GetPreparedImageBayerPattern | Unset = UNSET,
    auto_prepare: bool | Unset = UNSET,
) -> File | GetPreparedImageResponse400 | UnknownError | None:
    """Get Prepared Image

     Get the last prepared image. This is the image that is shown in NINA in the image dockable.

    Args:
        resize (bool | Unset):
        quality (int | Unset):
        size (str | Unset):
        scale (float | Unset):
        factor (float | Unset):
        black_clipping (float | Unset):
        unlinked (bool | Unset):
        debayer (bool | Unset):
        bayer_pattern (GetPreparedImageBayerPattern | Unset):
        auto_prepare (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        File | GetPreparedImageResponse400 | UnknownError
    """

    return (
        await asyncio_detailed(
            client=client,
            resize=resize,
            quality=quality,
            size=size,
            scale=scale,
            factor=factor,
            black_clipping=black_clipping,
            unlinked=unlinked,
            debayer=debayer,
            bayer_pattern=bayer_pattern,
            auto_prepare=auto_prepare,
        )
    ).parsed
