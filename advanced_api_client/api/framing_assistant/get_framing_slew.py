from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_framing_slew_response_200 import GetFramingSlewResponse200
from ...models.get_framing_slew_slew_option import GetFramingSlewSlewOption
from ...models.unknown_error import UnknownError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    slew_option: GetFramingSlewSlewOption | Unset = UNSET,
    wait_for_result: bool | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_slew_option: str | Unset = UNSET
    if not isinstance(slew_option, Unset):
        json_slew_option = slew_option.value

    params["slew_option"] = json_slew_option

    params["waitForResult"] = wait_for_result

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/framing/slew",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetFramingSlewResponse200 | UnknownError | None:
    if response.status_code == 200:
        response_200 = GetFramingSlewResponse200.from_dict(response.json())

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
) -> Response[GetFramingSlewResponse200 | UnknownError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    slew_option: GetFramingSlewSlewOption | Unset = UNSET,
    wait_for_result: bool | Unset = UNSET,
) -> Response[GetFramingSlewResponse200 | UnknownError]:
    """Slew

     Slew the mount to the current coordinates. This requires the framing assistant to be initalized,
    which can by achieved by openening it once.

    Args:
        slew_option (GetFramingSlewSlewOption | Unset):
        wait_for_result (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetFramingSlewResponse200 | UnknownError]
    """

    kwargs = _get_kwargs(
        slew_option=slew_option,
        wait_for_result=wait_for_result,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    slew_option: GetFramingSlewSlewOption | Unset = UNSET,
    wait_for_result: bool | Unset = UNSET,
) -> GetFramingSlewResponse200 | UnknownError | None:
    """Slew

     Slew the mount to the current coordinates. This requires the framing assistant to be initalized,
    which can by achieved by openening it once.

    Args:
        slew_option (GetFramingSlewSlewOption | Unset):
        wait_for_result (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetFramingSlewResponse200 | UnknownError
    """

    return sync_detailed(
        client=client,
        slew_option=slew_option,
        wait_for_result=wait_for_result,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    slew_option: GetFramingSlewSlewOption | Unset = UNSET,
    wait_for_result: bool | Unset = UNSET,
) -> Response[GetFramingSlewResponse200 | UnknownError]:
    """Slew

     Slew the mount to the current coordinates. This requires the framing assistant to be initalized,
    which can by achieved by openening it once.

    Args:
        slew_option (GetFramingSlewSlewOption | Unset):
        wait_for_result (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetFramingSlewResponse200 | UnknownError]
    """

    kwargs = _get_kwargs(
        slew_option=slew_option,
        wait_for_result=wait_for_result,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    slew_option: GetFramingSlewSlewOption | Unset = UNSET,
    wait_for_result: bool | Unset = UNSET,
) -> GetFramingSlewResponse200 | UnknownError | None:
    """Slew

     Slew the mount to the current coordinates. This requires the framing assistant to be initalized,
    which can by achieved by openening it once.

    Args:
        slew_option (GetFramingSlewSlewOption | Unset):
        wait_for_result (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetFramingSlewResponse200 | UnknownError
    """

    return (
        await asyncio_detailed(
            client=client,
            slew_option=slew_option,
            wait_for_result=wait_for_result,
        )
    ).parsed
