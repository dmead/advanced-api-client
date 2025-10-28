from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.framing_assistant_info import FramingAssistantInfo
from ...models.get_framing_determine_rotation_response_200_type_0 import GetFramingDetermineRotationResponse200Type0
from ...models.get_framing_determine_rotation_response_400 import GetFramingDetermineRotationResponse400
from ...models.unknown_error import UnknownError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    wait_for_result: bool | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["waitForResult"] = wait_for_result

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/framing/determine-rotation",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    FramingAssistantInfo
    | GetFramingDetermineRotationResponse200Type0
    | GetFramingDetermineRotationResponse400
    | UnknownError
    | None
):
    if response.status_code == 200:

        def _parse_response_200(data: object) -> FramingAssistantInfo | GetFramingDetermineRotationResponse200Type0:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_200_type_0 = GetFramingDetermineRotationResponse200Type0.from_dict(data)

                return response_200_type_0
            except:  # noqa: E722
                pass
            if not isinstance(data, dict):
                raise TypeError()
            response_200_type_1 = FramingAssistantInfo.from_dict(data)

            return response_200_type_1

        response_200 = _parse_response_200(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = GetFramingDetermineRotationResponse400.from_dict(response.json())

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
) -> Response[
    FramingAssistantInfo
    | GetFramingDetermineRotationResponse200Type0
    | GetFramingDetermineRotationResponse400
    | UnknownError
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    wait_for_result: bool | Unset = UNSET,
) -> Response[
    FramingAssistantInfo
    | GetFramingDetermineRotationResponse200Type0
    | GetFramingDetermineRotationResponse400
    | UnknownError
]:
    """Determine Rotation

     Determine rotation from camera. This does nothing else than what the button in the framing assistant
    does. If waitForResult is set to true, the method will wait until the rotation is determined. This
    will only work if an image is loaded in the framing assistant

    Args:
        wait_for_result (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[FramingAssistantInfo | GetFramingDetermineRotationResponse200Type0 | GetFramingDetermineRotationResponse400 | UnknownError]
    """

    kwargs = _get_kwargs(
        wait_for_result=wait_for_result,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    wait_for_result: bool | Unset = UNSET,
) -> (
    FramingAssistantInfo
    | GetFramingDetermineRotationResponse200Type0
    | GetFramingDetermineRotationResponse400
    | UnknownError
    | None
):
    """Determine Rotation

     Determine rotation from camera. This does nothing else than what the button in the framing assistant
    does. If waitForResult is set to true, the method will wait until the rotation is determined. This
    will only work if an image is loaded in the framing assistant

    Args:
        wait_for_result (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        FramingAssistantInfo | GetFramingDetermineRotationResponse200Type0 | GetFramingDetermineRotationResponse400 | UnknownError
    """

    return sync_detailed(
        client=client,
        wait_for_result=wait_for_result,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    wait_for_result: bool | Unset = UNSET,
) -> Response[
    FramingAssistantInfo
    | GetFramingDetermineRotationResponse200Type0
    | GetFramingDetermineRotationResponse400
    | UnknownError
]:
    """Determine Rotation

     Determine rotation from camera. This does nothing else than what the button in the framing assistant
    does. If waitForResult is set to true, the method will wait until the rotation is determined. This
    will only work if an image is loaded in the framing assistant

    Args:
        wait_for_result (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[FramingAssistantInfo | GetFramingDetermineRotationResponse200Type0 | GetFramingDetermineRotationResponse400 | UnknownError]
    """

    kwargs = _get_kwargs(
        wait_for_result=wait_for_result,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    wait_for_result: bool | Unset = UNSET,
) -> (
    FramingAssistantInfo
    | GetFramingDetermineRotationResponse200Type0
    | GetFramingDetermineRotationResponse400
    | UnknownError
    | None
):
    """Determine Rotation

     Determine rotation from camera. This does nothing else than what the button in the framing assistant
    does. If waitForResult is set to true, the method will wait until the rotation is determined. This
    will only work if an image is loaded in the framing assistant

    Args:
        wait_for_result (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        FramingAssistantInfo | GetFramingDetermineRotationResponse200Type0 | GetFramingDetermineRotationResponse400 | UnknownError
    """

    return (
        await asyncio_detailed(
            client=client,
            wait_for_result=wait_for_result,
        )
    ).parsed
