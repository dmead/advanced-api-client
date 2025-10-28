from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_equipment_camera_capture_response_200 import GetEquipmentCameraCaptureResponse200
from ...models.get_equipment_camera_capture_response_409 import GetEquipmentCameraCaptureResponse409
from ...models.unknown_error import UnknownError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    solve: bool | Unset = UNSET,
    duration: float | Unset = UNSET,
    gain: float | Unset = UNSET,
    get_result: bool | Unset = UNSET,
    resize: bool | Unset = UNSET,
    quality: float | Unset = UNSET,
    size: str | Unset = UNSET,
    scale: float | Unset = UNSET,
    stream: bool | Unset = UNSET,
    omit_image: bool | Unset = UNSET,
    wait_for_result: bool | Unset = UNSET,
    save: bool | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["solve"] = solve

    params["duration"] = duration

    params["gain"] = gain

    params["getResult"] = get_result

    params["resize"] = resize

    params["quality"] = quality

    params["size"] = size

    params["scale"] = scale

    params["stream"] = stream

    params["omitImage"] = omit_image

    params["waitForResult"] = wait_for_result

    params["save"] = save

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/equipment/camera/capture",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetEquipmentCameraCaptureResponse200 | GetEquipmentCameraCaptureResponse409 | UnknownError | None:
    if response.status_code == 200:
        response_200 = GetEquipmentCameraCaptureResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 409:
        response_409 = GetEquipmentCameraCaptureResponse409.from_dict(response.json())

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
) -> Response[GetEquipmentCameraCaptureResponse200 | GetEquipmentCameraCaptureResponse409 | UnknownError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    solve: bool | Unset = UNSET,
    duration: float | Unset = UNSET,
    gain: float | Unset = UNSET,
    get_result: bool | Unset = UNSET,
    resize: bool | Unset = UNSET,
    quality: float | Unset = UNSET,
    size: str | Unset = UNSET,
    scale: float | Unset = UNSET,
    stream: bool | Unset = UNSET,
    omit_image: bool | Unset = UNSET,
    wait_for_result: bool | Unset = UNSET,
    save: bool | Unset = UNSET,
) -> Response[GetEquipmentCameraCaptureResponse200 | GetEquipmentCameraCaptureResponse409 | UnknownError]:
    """Capture / Platesolve

     This endpoint captures and/or returns an image. Can optionally solve the image.

    Args:
        solve (bool | Unset):
        duration (float | Unset):
        gain (float | Unset):
        get_result (bool | Unset):
        resize (bool | Unset):
        quality (float | Unset):
        size (str | Unset):
        scale (float | Unset):
        stream (bool | Unset):
        omit_image (bool | Unset):
        wait_for_result (bool | Unset):
        save (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetEquipmentCameraCaptureResponse200 | GetEquipmentCameraCaptureResponse409 | UnknownError]
    """

    kwargs = _get_kwargs(
        solve=solve,
        duration=duration,
        gain=gain,
        get_result=get_result,
        resize=resize,
        quality=quality,
        size=size,
        scale=scale,
        stream=stream,
        omit_image=omit_image,
        wait_for_result=wait_for_result,
        save=save,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    solve: bool | Unset = UNSET,
    duration: float | Unset = UNSET,
    gain: float | Unset = UNSET,
    get_result: bool | Unset = UNSET,
    resize: bool | Unset = UNSET,
    quality: float | Unset = UNSET,
    size: str | Unset = UNSET,
    scale: float | Unset = UNSET,
    stream: bool | Unset = UNSET,
    omit_image: bool | Unset = UNSET,
    wait_for_result: bool | Unset = UNSET,
    save: bool | Unset = UNSET,
) -> GetEquipmentCameraCaptureResponse200 | GetEquipmentCameraCaptureResponse409 | UnknownError | None:
    """Capture / Platesolve

     This endpoint captures and/or returns an image. Can optionally solve the image.

    Args:
        solve (bool | Unset):
        duration (float | Unset):
        gain (float | Unset):
        get_result (bool | Unset):
        resize (bool | Unset):
        quality (float | Unset):
        size (str | Unset):
        scale (float | Unset):
        stream (bool | Unset):
        omit_image (bool | Unset):
        wait_for_result (bool | Unset):
        save (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetEquipmentCameraCaptureResponse200 | GetEquipmentCameraCaptureResponse409 | UnknownError
    """

    return sync_detailed(
        client=client,
        solve=solve,
        duration=duration,
        gain=gain,
        get_result=get_result,
        resize=resize,
        quality=quality,
        size=size,
        scale=scale,
        stream=stream,
        omit_image=omit_image,
        wait_for_result=wait_for_result,
        save=save,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    solve: bool | Unset = UNSET,
    duration: float | Unset = UNSET,
    gain: float | Unset = UNSET,
    get_result: bool | Unset = UNSET,
    resize: bool | Unset = UNSET,
    quality: float | Unset = UNSET,
    size: str | Unset = UNSET,
    scale: float | Unset = UNSET,
    stream: bool | Unset = UNSET,
    omit_image: bool | Unset = UNSET,
    wait_for_result: bool | Unset = UNSET,
    save: bool | Unset = UNSET,
) -> Response[GetEquipmentCameraCaptureResponse200 | GetEquipmentCameraCaptureResponse409 | UnknownError]:
    """Capture / Platesolve

     This endpoint captures and/or returns an image. Can optionally solve the image.

    Args:
        solve (bool | Unset):
        duration (float | Unset):
        gain (float | Unset):
        get_result (bool | Unset):
        resize (bool | Unset):
        quality (float | Unset):
        size (str | Unset):
        scale (float | Unset):
        stream (bool | Unset):
        omit_image (bool | Unset):
        wait_for_result (bool | Unset):
        save (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetEquipmentCameraCaptureResponse200 | GetEquipmentCameraCaptureResponse409 | UnknownError]
    """

    kwargs = _get_kwargs(
        solve=solve,
        duration=duration,
        gain=gain,
        get_result=get_result,
        resize=resize,
        quality=quality,
        size=size,
        scale=scale,
        stream=stream,
        omit_image=omit_image,
        wait_for_result=wait_for_result,
        save=save,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    solve: bool | Unset = UNSET,
    duration: float | Unset = UNSET,
    gain: float | Unset = UNSET,
    get_result: bool | Unset = UNSET,
    resize: bool | Unset = UNSET,
    quality: float | Unset = UNSET,
    size: str | Unset = UNSET,
    scale: float | Unset = UNSET,
    stream: bool | Unset = UNSET,
    omit_image: bool | Unset = UNSET,
    wait_for_result: bool | Unset = UNSET,
    save: bool | Unset = UNSET,
) -> GetEquipmentCameraCaptureResponse200 | GetEquipmentCameraCaptureResponse409 | UnknownError | None:
    """Capture / Platesolve

     This endpoint captures and/or returns an image. Can optionally solve the image.

    Args:
        solve (bool | Unset):
        duration (float | Unset):
        gain (float | Unset):
        get_result (bool | Unset):
        resize (bool | Unset):
        quality (float | Unset):
        size (str | Unset):
        scale (float | Unset):
        stream (bool | Unset):
        omit_image (bool | Unset):
        wait_for_result (bool | Unset):
        save (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetEquipmentCameraCaptureResponse200 | GetEquipmentCameraCaptureResponse409 | UnknownError
    """

    return (
        await asyncio_detailed(
            client=client,
            solve=solve,
            duration=duration,
            gain=gain,
            get_result=get_result,
            resize=resize,
            quality=quality,
            size=size,
            scale=scale,
            stream=stream,
            omit_image=omit_image,
            wait_for_result=wait_for_result,
            save=save,
        )
    ).parsed
