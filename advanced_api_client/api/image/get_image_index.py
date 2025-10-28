from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_image_index_bayer_pattern import GetImageIndexBayerPattern
from ...models.get_image_index_image_type import GetImageIndexImageType
from ...models.get_image_index_response_200 import GetImageIndexResponse200
from ...models.get_image_index_response_400 import GetImageIndexResponse400
from ...models.unknown_error import UnknownError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    index: int,
    *,
    resize: bool | Unset = UNSET,
    quality: int | Unset = UNSET,
    size: str | Unset = UNSET,
    scale: float | Unset = UNSET,
    factor: float | Unset = UNSET,
    black_clipping: float | Unset = UNSET,
    unlinked: bool | Unset = UNSET,
    stream: bool | Unset = UNSET,
    debayer: bool | Unset = UNSET,
    bayer_pattern: GetImageIndexBayerPattern | Unset = UNSET,
    auto_prepare: bool | Unset = UNSET,
    image_type: GetImageIndexImageType | Unset = UNSET,
    raw_fits: bool | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["resize"] = resize

    params["quality"] = quality

    params["size"] = size

    params["scale"] = scale

    params["factor"] = factor

    params["blackClipping"] = black_clipping

    params["unlinked"] = unlinked

    params["stream"] = stream

    params["debayer"] = debayer

    json_bayer_pattern: str | Unset = UNSET
    if not isinstance(bayer_pattern, Unset):
        json_bayer_pattern = bayer_pattern.value

    params["bayerPattern"] = json_bayer_pattern

    params["autoPrepare"] = auto_prepare

    json_image_type: str | Unset = UNSET
    if not isinstance(image_type, Unset):
        json_image_type = image_type.value

    params["imageType"] = json_image_type

    params["raw_fits"] = raw_fits

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/image/{index}",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetImageIndexResponse200 | GetImageIndexResponse400 | UnknownError | None:
    if response.status_code == 200:
        response_200 = GetImageIndexResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = GetImageIndexResponse400.from_dict(response.json())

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
) -> Response[GetImageIndexResponse200 | GetImageIndexResponse400 | UnknownError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    index: int,
    *,
    client: AuthenticatedClient | Client,
    resize: bool | Unset = UNSET,
    quality: int | Unset = UNSET,
    size: str | Unset = UNSET,
    scale: float | Unset = UNSET,
    factor: float | Unset = UNSET,
    black_clipping: float | Unset = UNSET,
    unlinked: bool | Unset = UNSET,
    stream: bool | Unset = UNSET,
    debayer: bool | Unset = UNSET,
    bayer_pattern: GetImageIndexBayerPattern | Unset = UNSET,
    auto_prepare: bool | Unset = UNSET,
    image_type: GetImageIndexImageType | Unset = UNSET,
    raw_fits: bool | Unset = UNSET,
) -> Response[GetImageIndexResponse200 | GetImageIndexResponse400 | UnknownError]:
    """Get Image

     Get image

    Args:
        index (int):
        resize (bool | Unset):
        quality (int | Unset):
        size (str | Unset):
        scale (float | Unset):
        factor (float | Unset):
        black_clipping (float | Unset):
        unlinked (bool | Unset):
        stream (bool | Unset):
        debayer (bool | Unset):
        bayer_pattern (GetImageIndexBayerPattern | Unset):
        auto_prepare (bool | Unset):
        image_type (GetImageIndexImageType | Unset):
        raw_fits (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetImageIndexResponse200 | GetImageIndexResponse400 | UnknownError]
    """

    kwargs = _get_kwargs(
        index=index,
        resize=resize,
        quality=quality,
        size=size,
        scale=scale,
        factor=factor,
        black_clipping=black_clipping,
        unlinked=unlinked,
        stream=stream,
        debayer=debayer,
        bayer_pattern=bayer_pattern,
        auto_prepare=auto_prepare,
        image_type=image_type,
        raw_fits=raw_fits,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    index: int,
    *,
    client: AuthenticatedClient | Client,
    resize: bool | Unset = UNSET,
    quality: int | Unset = UNSET,
    size: str | Unset = UNSET,
    scale: float | Unset = UNSET,
    factor: float | Unset = UNSET,
    black_clipping: float | Unset = UNSET,
    unlinked: bool | Unset = UNSET,
    stream: bool | Unset = UNSET,
    debayer: bool | Unset = UNSET,
    bayer_pattern: GetImageIndexBayerPattern | Unset = UNSET,
    auto_prepare: bool | Unset = UNSET,
    image_type: GetImageIndexImageType | Unset = UNSET,
    raw_fits: bool | Unset = UNSET,
) -> GetImageIndexResponse200 | GetImageIndexResponse400 | UnknownError | None:
    """Get Image

     Get image

    Args:
        index (int):
        resize (bool | Unset):
        quality (int | Unset):
        size (str | Unset):
        scale (float | Unset):
        factor (float | Unset):
        black_clipping (float | Unset):
        unlinked (bool | Unset):
        stream (bool | Unset):
        debayer (bool | Unset):
        bayer_pattern (GetImageIndexBayerPattern | Unset):
        auto_prepare (bool | Unset):
        image_type (GetImageIndexImageType | Unset):
        raw_fits (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetImageIndexResponse200 | GetImageIndexResponse400 | UnknownError
    """

    return sync_detailed(
        index=index,
        client=client,
        resize=resize,
        quality=quality,
        size=size,
        scale=scale,
        factor=factor,
        black_clipping=black_clipping,
        unlinked=unlinked,
        stream=stream,
        debayer=debayer,
        bayer_pattern=bayer_pattern,
        auto_prepare=auto_prepare,
        image_type=image_type,
        raw_fits=raw_fits,
    ).parsed


async def asyncio_detailed(
    index: int,
    *,
    client: AuthenticatedClient | Client,
    resize: bool | Unset = UNSET,
    quality: int | Unset = UNSET,
    size: str | Unset = UNSET,
    scale: float | Unset = UNSET,
    factor: float | Unset = UNSET,
    black_clipping: float | Unset = UNSET,
    unlinked: bool | Unset = UNSET,
    stream: bool | Unset = UNSET,
    debayer: bool | Unset = UNSET,
    bayer_pattern: GetImageIndexBayerPattern | Unset = UNSET,
    auto_prepare: bool | Unset = UNSET,
    image_type: GetImageIndexImageType | Unset = UNSET,
    raw_fits: bool | Unset = UNSET,
) -> Response[GetImageIndexResponse200 | GetImageIndexResponse400 | UnknownError]:
    """Get Image

     Get image

    Args:
        index (int):
        resize (bool | Unset):
        quality (int | Unset):
        size (str | Unset):
        scale (float | Unset):
        factor (float | Unset):
        black_clipping (float | Unset):
        unlinked (bool | Unset):
        stream (bool | Unset):
        debayer (bool | Unset):
        bayer_pattern (GetImageIndexBayerPattern | Unset):
        auto_prepare (bool | Unset):
        image_type (GetImageIndexImageType | Unset):
        raw_fits (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetImageIndexResponse200 | GetImageIndexResponse400 | UnknownError]
    """

    kwargs = _get_kwargs(
        index=index,
        resize=resize,
        quality=quality,
        size=size,
        scale=scale,
        factor=factor,
        black_clipping=black_clipping,
        unlinked=unlinked,
        stream=stream,
        debayer=debayer,
        bayer_pattern=bayer_pattern,
        auto_prepare=auto_prepare,
        image_type=image_type,
        raw_fits=raw_fits,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    index: int,
    *,
    client: AuthenticatedClient | Client,
    resize: bool | Unset = UNSET,
    quality: int | Unset = UNSET,
    size: str | Unset = UNSET,
    scale: float | Unset = UNSET,
    factor: float | Unset = UNSET,
    black_clipping: float | Unset = UNSET,
    unlinked: bool | Unset = UNSET,
    stream: bool | Unset = UNSET,
    debayer: bool | Unset = UNSET,
    bayer_pattern: GetImageIndexBayerPattern | Unset = UNSET,
    auto_prepare: bool | Unset = UNSET,
    image_type: GetImageIndexImageType | Unset = UNSET,
    raw_fits: bool | Unset = UNSET,
) -> GetImageIndexResponse200 | GetImageIndexResponse400 | UnknownError | None:
    """Get Image

     Get image

    Args:
        index (int):
        resize (bool | Unset):
        quality (int | Unset):
        size (str | Unset):
        scale (float | Unset):
        factor (float | Unset):
        black_clipping (float | Unset):
        unlinked (bool | Unset):
        stream (bool | Unset):
        debayer (bool | Unset):
        bayer_pattern (GetImageIndexBayerPattern | Unset):
        auto_prepare (bool | Unset):
        image_type (GetImageIndexImageType | Unset):
        raw_fits (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetImageIndexResponse200 | GetImageIndexResponse400 | UnknownError
    """

    return (
        await asyncio_detailed(
            index=index,
            client=client,
            resize=resize,
            quality=quality,
            size=size,
            scale=scale,
            factor=factor,
            black_clipping=black_clipping,
            unlinked=unlinked,
            stream=stream,
            debayer=debayer,
            bayer_pattern=bayer_pattern,
            auto_prepare=auto_prepare,
            image_type=image_type,
            raw_fits=raw_fits,
        )
    ).parsed
