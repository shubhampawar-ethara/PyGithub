from __future__ import annotations
from datetime import datetime
from typing import Any
import github.GithubObject
import github.NamedUser
from github.GithubObject import Attribute, CompletableGithubObject, NotSet

class DiscussionCommentBase(CompletableGithubObject):
    """
    This class represents a the shared attributes between RepositoryDiscussionComment and TeamDiscussionComment
    https://docs.github.com/en/graphql/reference/objects#discussioncomment
    https://docs.github.com/de/rest/teams/discussion-comments
    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'node_id': self._node_id.value})

    @property
    def author(self) -> github.NamedUser.NamedUser | None:
        pass

    @property
    def body(self) -> str:
        pass

    @property
    def body_html(self) -> str:
        pass

    @property
    def created_at(self) -> datetime:
        pass

    @property
    def html_url(self) -> str:
        pass

    @property
    def last_edited_at(self) -> datetime:
        pass

    @property
    def node_id(self) -> str:
        pass

    @property
    def updated_at(self) -> datetime:
        pass

    @property
    def url(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass