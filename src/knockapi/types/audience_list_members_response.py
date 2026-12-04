# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from .shared import page_info
from .._models import BaseModel
from .audience_member import AudienceMember

__all__ = ["AudienceListMembersResponse", "PageInfo"]


class PageInfo(page_info.PageInfo):
    """Pagination information for a list of resources."""

    limit: int
    """Same as `page_size`."""

    total_count: Optional[int] = None
    """The total number of members. `null` for dynamic audiences."""


class AudienceListMembersResponse(BaseModel):
    """A paginated list of audience members."""

    entries: List[AudienceMember]
    """A list of audience members."""

    page_info: PageInfo
    """Pagination information for a list of resources."""
