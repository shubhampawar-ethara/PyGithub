from __future__ import annotations
from typing import Any
from github.DiscussionBase import DiscussionBase
from github.GithubObject import Attribute, NotSet

class TeamDiscussion(DiscussionBase):
    """
    This class represents TeamDiscussions.

    The reference can be found here
    https://docs.github.com/en/rest/reference/teams#discussions

    The OpenAPI schema can be found at

    - /components/schemas/team-discussion

    """

    def _initAttributes(self) -> None:
        pass

    @property
    def body_version(self) -> str:
        pass

    @property
    def comments_count(self) -> int:
        pass

    @property
    def comments_url(self) -> str:
        pass

    @property
    def html_url(self) -> str:
        pass

    @property
    def node_id(self) -> str:
        pass

    @property
    def pinned(self) -> bool:
        pass

    @property
    def private(self) -> bool:
        pass

    @property
    def team_url(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass