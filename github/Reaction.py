from __future__ import annotations
from datetime import datetime
from typing import TYPE_CHECKING, Any
from typing_extensions import deprecated
import github.Consts
import github.NamedUser
import github.Organization
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet
if TYPE_CHECKING:
    from github.NamedUser import NamedUser

class Reaction(NonCompletableGithubObject):
    """
    This class represents Reactions.

    The reference can be found here
    https://docs.github.com/en/rest/reference/reactions

    The OpenAPI schema can be found at

    - /components/schemas/reaction

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'id': self._id.value, 'user': self._user.value})

    @property
    def content(self) -> str:
        pass

    @property
    def created_at(self) -> datetime:
        pass

    @property
    def id(self) -> int:
        pass

    @property
    def node_id(self) -> str:
        pass

    @property
    def user(self) -> NamedUser:
        pass

    @deprecated('Deprecated, use IssueComment.delete_reaction, PullRequestComment.delete_reaction, CommitComment.delete_reaction or Issue.delete_reaction')
    def delete(self) -> None:
        """
        :calls: `DELETE /reactions/{id} <https://docs.github.com/en/rest/reference/reactions#delete-a-reaction-legacy>`_
        :rtype: None
        """
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass