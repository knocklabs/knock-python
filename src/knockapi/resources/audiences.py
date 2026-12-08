# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable

import httpx

from ..types import audience_add_members_params, audience_list_members_params, audience_remove_members_params
from .._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
from .._utils import path_template, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.audience_member_request_param import AudienceMemberRequestParam
from ..types.audience_list_members_response import AudienceListMembersResponse

__all__ = ["AudiencesResource", "AsyncAudiencesResource"]


class AudiencesResource(SyncAPIResource):
    """An Audience is a segment of users."""

    @cached_property
    def with_raw_response(self) -> AudiencesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/knocklabs/knock-python#accessing-raw-response-data-eg-headers
        """
        return AudiencesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AudiencesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/knocklabs/knock-python#with_streaming_response
        """
        return AudiencesResourceWithStreamingResponse(self)

    def add_members(
        self,
        key: str,
        *,
        members: Iterable[AudienceMemberRequestParam],
        create_audience: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> None:
        """
        Adds one or more members to the specified audience.

        Args:
          members: A list of audience members to add. You can add up to 1,000 members per request.

          create_audience: Create the audience if it does not exist.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not key:
            raise ValueError(f"Expected a non-empty value for `key` but received {key!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._post(
            path_template("/v1/audiences/{key}/members", key=key),
            body=maybe_transform({"members": members}, audience_add_members_params.AudienceAddMembersParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
                query=maybe_transform(
                    {"create_audience": create_audience}, audience_add_members_params.AudienceAddMembersParams
                ),
            ),
            cast_to=NoneType,
        )

    def list_members(
        self,
        key: str,
        *,
        after: str | Omit = omit,
        before: str | Omit = omit,
        page_size: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AudienceListMembersResponse:
        """
        Returns a paginated list of members for the specified audience.

        Static audiences list members by the time they were added, newest first.

        Dynamic audiences list their current members ordered by user ID. They support
        only forward pagination with `after` and return a `null` `total_count`.

        The rate limit depends on the audience type. Static audiences use tier 4, and
        dynamic audiences use tier 2. Requests for static audiences and requests for
        dynamic audiences count against separate limits. We plan to change this endpoint
        to tier 2 for all audience types in a future release. Design your integration
        for tier 2 now.

        Args:
          after: The cursor to fetch entries after.

          before: The cursor to fetch entries before. Static audiences only.

          page_size: The number of members per page (defaults to 25). Static audiences return at most
              25 members per page, and dynamic audiences return at most 1,000. A larger value
              returns the maximum. For dynamic audiences, set `page_size` up to 1,000 to list
              many members.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not key:
            raise ValueError(f"Expected a non-empty value for `key` but received {key!r}")
        return self._get(
            path_template("/v1/audiences/{key}/members", key=key),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "after": after,
                        "before": before,
                        "page_size": page_size,
                    },
                    audience_list_members_params.AudienceListMembersParams,
                ),
            ),
            cast_to=AudienceListMembersResponse,
        )

    def remove_members(
        self,
        key: str,
        *,
        members: Iterable[AudienceMemberRequestParam],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> None:
        """
        Removes one or more members from the specified audience.

        Args:
          members: A list of audience members to remove. You can remove up to 1,000 members per
              request.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not key:
            raise ValueError(f"Expected a non-empty value for `key` but received {key!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/v1/audiences/{key}/members", key=key),
            body=maybe_transform({"members": members}, audience_remove_members_params.AudienceRemoveMembersParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=NoneType,
        )


class AsyncAudiencesResource(AsyncAPIResource):
    """An Audience is a segment of users."""

    @cached_property
    def with_raw_response(self) -> AsyncAudiencesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/knocklabs/knock-python#accessing-raw-response-data-eg-headers
        """
        return AsyncAudiencesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncAudiencesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/knocklabs/knock-python#with_streaming_response
        """
        return AsyncAudiencesResourceWithStreamingResponse(self)

    async def add_members(
        self,
        key: str,
        *,
        members: Iterable[AudienceMemberRequestParam],
        create_audience: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> None:
        """
        Adds one or more members to the specified audience.

        Args:
          members: A list of audience members to add. You can add up to 1,000 members per request.

          create_audience: Create the audience if it does not exist.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not key:
            raise ValueError(f"Expected a non-empty value for `key` but received {key!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._post(
            path_template("/v1/audiences/{key}/members", key=key),
            body=await async_maybe_transform(
                {"members": members}, audience_add_members_params.AudienceAddMembersParams
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
                query=await async_maybe_transform(
                    {"create_audience": create_audience}, audience_add_members_params.AudienceAddMembersParams
                ),
            ),
            cast_to=NoneType,
        )

    async def list_members(
        self,
        key: str,
        *,
        after: str | Omit = omit,
        before: str | Omit = omit,
        page_size: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AudienceListMembersResponse:
        """
        Returns a paginated list of members for the specified audience.

        Static audiences list members by the time they were added, newest first.

        Dynamic audiences list their current members ordered by user ID. They support
        only forward pagination with `after` and return a `null` `total_count`.

        The rate limit depends on the audience type. Static audiences use tier 4, and
        dynamic audiences use tier 2. Requests for static audiences and requests for
        dynamic audiences count against separate limits. We plan to change this endpoint
        to tier 2 for all audience types in a future release. Design your integration
        for tier 2 now.

        Args:
          after: The cursor to fetch entries after.

          before: The cursor to fetch entries before. Static audiences only.

          page_size: The number of members per page (defaults to 25). Static audiences return at most
              25 members per page, and dynamic audiences return at most 1,000. A larger value
              returns the maximum. For dynamic audiences, set `page_size` up to 1,000 to list
              many members.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not key:
            raise ValueError(f"Expected a non-empty value for `key` but received {key!r}")
        return await self._get(
            path_template("/v1/audiences/{key}/members", key=key),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "after": after,
                        "before": before,
                        "page_size": page_size,
                    },
                    audience_list_members_params.AudienceListMembersParams,
                ),
            ),
            cast_to=AudienceListMembersResponse,
        )

    async def remove_members(
        self,
        key: str,
        *,
        members: Iterable[AudienceMemberRequestParam],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> None:
        """
        Removes one or more members from the specified audience.

        Args:
          members: A list of audience members to remove. You can remove up to 1,000 members per
              request.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not key:
            raise ValueError(f"Expected a non-empty value for `key` but received {key!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/v1/audiences/{key}/members", key=key),
            body=await async_maybe_transform(
                {"members": members}, audience_remove_members_params.AudienceRemoveMembersParams
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=NoneType,
        )


class AudiencesResourceWithRawResponse:
    def __init__(self, audiences: AudiencesResource) -> None:
        self._audiences = audiences

        self.add_members = to_raw_response_wrapper(
            audiences.add_members,
        )
        self.list_members = to_raw_response_wrapper(
            audiences.list_members,
        )
        self.remove_members = to_raw_response_wrapper(
            audiences.remove_members,
        )


class AsyncAudiencesResourceWithRawResponse:
    def __init__(self, audiences: AsyncAudiencesResource) -> None:
        self._audiences = audiences

        self.add_members = async_to_raw_response_wrapper(
            audiences.add_members,
        )
        self.list_members = async_to_raw_response_wrapper(
            audiences.list_members,
        )
        self.remove_members = async_to_raw_response_wrapper(
            audiences.remove_members,
        )


class AudiencesResourceWithStreamingResponse:
    def __init__(self, audiences: AudiencesResource) -> None:
        self._audiences = audiences

        self.add_members = to_streamed_response_wrapper(
            audiences.add_members,
        )
        self.list_members = to_streamed_response_wrapper(
            audiences.list_members,
        )
        self.remove_members = to_streamed_response_wrapper(
            audiences.remove_members,
        )


class AsyncAudiencesResourceWithStreamingResponse:
    def __init__(self, audiences: AsyncAudiencesResource) -> None:
        self._audiences = audiences

        self.add_members = async_to_streamed_response_wrapper(
            audiences.add_members,
        )
        self.list_members = async_to_streamed_response_wrapper(
            audiences.list_members,
        )
        self.remove_members = async_to_streamed_response_wrapper(
            audiences.remove_members,
        )
