from http import HTTPStatus
from io import BytesIO
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_image_thumbnail_index_image_type import GetImageThumbnailIndexImageType
from ...models.get_image_thumbnail_index_response_400 import GetImageThumbnailIndexResponse400
from ...models.unknown_error import UnknownError
from ...types import UNSET, File, Response, Unset


def _get_kwargs(
    index: int,
    *,
    image_type: GetImageThumbnailIndexImageType | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_image_type: str | Unset = UNSET
    if not isinstance(image_type, Unset):
        json_image_type = image_type.value

    params["imageType"] = json_image_type

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/image/thumbnail/{index}",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> File | GetImageThumbnailIndexResponse400 | UnknownError | None:
    if response.status_code == 200:
        response_200 = File(payload=BytesIO(response.content))

        return response_200

    if response.status_code == 400:
        response_400 = GetImageThumbnailIndexResponse400.from_dict(response.json())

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
) -> Response[File | GetImageThumbnailIndexResponse400 | UnknownError]:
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
    image_type: GetImageThumbnailIndexImageType | Unset = UNSET,
) -> Response[File | GetImageThumbnailIndexResponse400 | UnknownError]:
    """Get Thumbnail

     Get the thumbnail of an image. This requies Create Thumbnails to be enabled in NINA. Otherwise, use
    the image endpoint and resize the image. This thumbnail has a width of 256px.

    Args:
        index (int):
        image_type (GetImageThumbnailIndexImageType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[File | GetImageThumbnailIndexResponse400 | UnknownError]
    """

    kwargs = _get_kwargs(
        index=index,
        image_type=image_type,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    index: int,
    *,
    client: AuthenticatedClient | Client,
    image_type: GetImageThumbnailIndexImageType | Unset = UNSET,
) -> File | GetImageThumbnailIndexResponse400 | UnknownError | None:
    """Get Thumbnail

     Get the thumbnail of an image. This requies Create Thumbnails to be enabled in NINA. Otherwise, use
    the image endpoint and resize the image. This thumbnail has a width of 256px.

    Args:
        index (int):
        image_type (GetImageThumbnailIndexImageType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        File | GetImageThumbnailIndexResponse400 | UnknownError
    """

    return sync_detailed(
        index=index,
        client=client,
        image_type=image_type,
    ).parsed


async def asyncio_detailed(
    index: int,
    *,
    client: AuthenticatedClient | Client,
    image_type: GetImageThumbnailIndexImageType | Unset = UNSET,
) -> Response[File | GetImageThumbnailIndexResponse400 | UnknownError]:
    """Get Thumbnail

     Get the thumbnail of an image. This requies Create Thumbnails to be enabled in NINA. Otherwise, use
    the image endpoint and resize the image. This thumbnail has a width of 256px.

    Args:
        index (int):
        image_type (GetImageThumbnailIndexImageType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[File | GetImageThumbnailIndexResponse400 | UnknownError]
    """

    kwargs = _get_kwargs(
        index=index,
        image_type=image_type,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    index: int,
    *,
    client: AuthenticatedClient | Client,
    image_type: GetImageThumbnailIndexImageType | Unset = UNSET,
) -> File | GetImageThumbnailIndexResponse400 | UnknownError | None:
    """Get Thumbnail

     Get the thumbnail of an image. This requies Create Thumbnails to be enabled in NINA. Otherwise, use
    the image endpoint and resize the image. This thumbnail has a width of 256px.

    Args:
        index (int):
        image_type (GetImageThumbnailIndexImageType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        File | GetImageThumbnailIndexResponse400 | UnknownError
    """

    return (
        await asyncio_detailed(
            index=index,
            client=client,
            image_type=image_type,
        )
    ).parsed
