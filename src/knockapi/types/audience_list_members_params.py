# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["AudienceListMembersParams"]


class AudienceListMembersParams(TypedDict, total=False):
    after: str
    """The cursor to fetch entries after."""

    before: str
    """The cursor to fetch entries before. Static audiences only."""

    page_size: int
    """The number of members per page (defaults to 25).

    Static audiences return at most 25 members per page, and dynamic audiences
    return at most 1,000. A larger value returns the maximum. For dynamic audiences,
    set `page_size` up to 1,000 to list many members.
    """
