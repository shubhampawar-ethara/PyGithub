from __future__ import annotations
from datetime import date, datetime
from typing import Any
import github.GithubObject
import github.Label
import github.NamedUser
import github.Organization
import github.PaginatedList
from github.GithubObject import Attribute, CompletableGithubObject, NotSet, Opt, is_defined
from github.PaginatedList import PaginatedList

class Milestone(CompletableGithubObject):
    """
    This class represents Milestones.

    The reference can be found here
    https://docs.github.com/en/rest/reference/issues#milestones

    The OpenAPI schema can be found at

    - /components/schemas/issue-event-milestone
    - /components/schemas/milestone
    - /components/schemas/nullable-milestone

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'number': self._number.value, 'title': self._title.value})

    @property
    def _identity(self) -> int:
        pass

    @property
    def closed_at(self) -> datetime:
        pass

    @property
    def closed_issues(self) -> int:
        pass

    @property
    def created_at(self) -> datetime:
        pass

    @property
    def creator(self) -> github.NamedUser.NamedUser:
        pass

    @property
    def description(self) -> str:
        pass

    @property
    def due_on(self) -> datetime | None:
        pass

    @property
    def html_url(self) -> str:
        pass

    @property
    def id(self) -> int:
        pass

    @property
    def labels_url(self) -> str:
        pass

    @property
    def node_id(self) -> str:
        pass

    @property
    def number(self) -> int:
        pass

    @property
    def open_issues(self) -> int:
        pass

    @property
    def state(self) -> str:
        pass

    @property
    def title(self) -> str:
        pass

    @property
    def updated_at(self) -> datetime:
        pass

    @property
    def url(self) -> str:
        pass

    def delete(self) -> None:
        """
        :calls: `DELETE /repos/{owner}/{repo}/milestones/{milestone_number} <https://docs.github.com/en/rest/reference/issues#milestones>`_
        """
        pass

    def edit(self, title: str, state: Opt[str]=NotSet, description: Opt[str]=NotSet, due_on: Opt[date]=NotSet) -> None:
        """
        :calls: `PATCH /repos/{owner}/{repo}/milestones/{milestone_number} <https://docs.github.com/en/rest/reference/issues#milestones>`_
        """
        pass

    def get_labels(self) -> PaginatedList[github.Label.Label]:
        """
        :calls: `GET /repos/{owner}/{repo}/milestones/{milestone_number}/labels <https://docs.github.com/en/rest/reference/issues#labels>`_
        """
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass