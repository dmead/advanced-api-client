from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_image_history_image_type import GetImageHistoryImageType
from ...models.get_image_history_response_200 import GetImageHistoryResponse200
from ...models.get_image_history_response_400 import GetImageHistoryResponse400
from ...models.unknown_error import UnknownError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    all_: bool | Unset = UNSET,
    index: int | Unset = UNSET,
    count: bool | Unset = UNSET,
    image_type: GetImageHistoryImageType | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["all"] = all_

    params["index"] = index

    params["count"] = count

    json_image_type: str | Unset = UNSET
    if not isinstance(image_type, Unset):
        json_image_type = image_type.value

    params["imageType"] = json_image_type

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/image-history",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetImageHistoryResponse200 | GetImageHistoryResponse400 | UnknownError | None:
    if response.status_code == 200:
        response_200 = GetImageHistoryResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = GetImageHistoryResponse400.from_dict(response.json())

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
) -> Response[GetImageHistoryResponse200 | GetImageHistoryResponse400 | UnknownError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    all_: bool | Unset = UNSET,
    index: int | Unset = UNSET,
    count: bool | Unset = UNSET,
    image_type: GetImageHistoryImageType | Unset = UNSET,
) -> Response[GetImageHistoryResponse200 | GetImageHistoryResponse400 | UnknownError]:
    """Get Image History

     Get image history. Only one parameter is required

    Args:
        all_ (bool | Unset):
        index (int | Unset):
        count (bool | Unset):
        image_type (GetImageHistoryImageType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetImageHistoryResponse200 | GetImageHistoryResponse400 | UnknownError]
    """

    kwargs = _get_kwargs(
        all_=all_,
        index=index,
        count=count,
        image_type=image_type,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    all_: bool | Unset = UNSET,
    index: int | Unset = UNSET,
    count: bool | Unset = UNSET,
    image_type: GetImageHistoryImageType | Unset = UNSET,
) -> GetImageHistoryResponse200 | GetImageHistoryResponse400 | UnknownError | None:
    """Get Image History

     Get image history. Only one parameter is required

    Args:
        all_ (bool | Unset):
        index (int | Unset):
        count (bool | Unset):
        image_type (GetImageHistoryImageType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetImageHistoryResponse200 | GetImageHistoryResponse400 | UnknownError
    """

    return sync_detailed(
        client=client,
        all_=all_,
        index=index,
        count=count,
        image_type=image_type,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    all_: bool | Unset = UNSET,
    index: int | Unset = UNSET,
    count: bool | Unset = UNSET,
    image_type: GetImageHistoryImageType | Unset = UNSET,
) -> Response[GetImageHistoryResponse200 | GetImageHistoryResponse400 | UnknownError]:
    """Get Image History

     Get image history. Only one parameter is required

    Args:
        all_ (bool | Unset):
        index (int | Unset):
        count (bool | Unset):
        image_type (GetImageHistoryImageType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetImageHistoryResponse200 | GetImageHistoryResponse400 | UnknownError]
    """

    kwargs = _get_kwargs(
        all_=all_,
        index=index,
        count=count,
        image_type=image_type,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    all_: bool | Unset = UNSET,
    index: int | Unset = UNSET,
    count: bool | Unset = UNSET,
    image_type: GetImageHistoryImageType | Unset = UNSET,
) -> GetImageHistoryResponse200 | GetImageHistoryResponse400 | UnknownError | None:
    """Get Image History

     Get image history. Only one parameter is required

    Args:
        all_ (bool | Unset):
        index (int | Unset):
        count (bool | Unset):
        image_type (GetImageHistoryImageType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetImageHistoryResponse200 | GetImageHistoryResponse400 | UnknownError
    """

    return (
        await asyncio_detailed(
            client=client,
            all_=all_,
            index=index,
            count=count,
            image_type=image_type,
        )
    ).parsed
