from __future__ import annotations
from datetime import datetime
from typing import TYPE_CHECKING, Any
import github.GithubObject
import github.NamedUser
import github.Organization
from github import Consts
from github.GithubObject import Attribute, CompletableGithubObject, NotSet
from github.PaginatedList import PaginatedList
if TYPE_CHECKING:
    from github.NamedUser import NamedUser
    from github.Organization import Organization
    from github.Reaction import Reaction

class CommitComment(CompletableGithubObject):
    """
    This class represents CommitComments.

    The reference can be found here
    https://docs.github.com/en/rest/reference/repos#comments

    The OpenAPI schema can be found at

    - /components/schemas/commit-comment

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'id': self._id.value, 'user': self._user.value})

    @property
    def author_association(self) -> str:
        pass

    @property
    def body(self) -> str:
        pass

    @property
    def commit_id(self) -> str:
        pass

    @property
    def created_at(self) -> datetime:
        pass

    @property
    def html_url(self) -> str:
        pass

    @property
    def id(self) -> int:
        pass

    @property
    def line(self) -> int:
        pass

    @property
    def node_id(self) -> str:
        pass

    @property
    def path(self) -> str:
        pass

    @property
    def position(self) -> int:
        pass

    @property
    def reactions(self) -> dict[str, Any]:
        pass

    @property
    def updated_at(self) -> datetime:
        pass

    @property
    def url(self) -> str:
        pass

    @property
    def user(self) -> NamedUser | Organization:
        pass

    def delete(self) -> None:
        """
        :calls: `DELETE /repos/{owner}/{repo}/comments/{comment_id} <https://docs.github.com/en/rest/reference/repos#comments>`_
        :rtype: None
        """
        pass

    def edit(self, body: str) -> None:
        """
        :calls: `PATCH /repos/{owner}/{repo}/comments/{comment_id} <https://docs.github.com/en/rest/reference/repos#comments>`_
        """
        pass

    def get_reactions(self) -> PaginatedList[Reaction]:
        """
        :calls: `GET /repos/{owner}/{repo}/comments/{comment_id}/reactions
                <https://docs.github.com/en/rest/reference/reactions#list-reactions-for-a-commit-comment>`_
        :return: :class: :class:`github.PaginatedList.PaginatedList` of :class:`github.Reaction.Reaction`
        """
        pass

    def create_reaction(self, reaction_type: str) -> Reaction:
        """
        :calls: `POST /repos/{owner}/{repo}/comments/{comment_id}/reactions
                <https://docs.github.com/en/rest/reference/reactions#create-reaction-for-a-commit-comment>`_
        """
        pass

    def delete_reaction(self, reaction_id: int) -> bool:
        """
        :calls: `DELETE /repos/{owner}/{repo}/comments/{comment_id}/reactions/{reaction_id}
                <https://docs.github.com/en/rest/reference/reactions#delete-a-commit-comment-reaction>`_
        :param reaction_id: integer
        :rtype: bool
        """
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass