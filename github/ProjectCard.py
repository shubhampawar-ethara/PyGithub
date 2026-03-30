from __future__ import annotations
from datetime import datetime
from typing import Any
import github.Issue
import github.NamedUser
import github.Organization
import github.ProjectColumn
import github.PullRequest
from github import Consts
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet, Opt

class ProjectCard(NonCompletableGithubObject):
    """
    This class represents Project Cards.

    The reference can be found here
    https://docs.github.com/en/rest/reference/projects#cards

    The OpenAPI schema can be found at

    - /components/schemas/project-card

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'id': self._id.value})

    @property
    def archived(self) -> bool:
        pass

    @property
    def column_name(self) -> str:
        pass

    @property
    def column_url(self) -> str:
        pass

    @property
    def content_url(self) -> str:
        pass

    @property
    def created_at(self) -> datetime:
        pass

    @property
    def creator(self) -> github.NamedUser.NamedUser:
        pass

    @property
    def id(self) -> int:
        pass

    @property
    def node_id(self) -> str:
        pass

    @property
    def note(self) -> str:
        pass

    @property
    def project_id(self) -> str:
        pass

    @property
    def project_url(self) -> str:
        pass

    @property
    def updated_at(self) -> datetime:
        pass

    @property
    def url(self) -> str:
        pass

    def get_content(self, content_type: Opt[str]=NotSet) -> github.PullRequest.PullRequest | github.Issue.Issue | None:
        """
        :calls: `GET /repos/{owner}/{repo}/pulls/{pull_number} <https://docs.github.com/en/rest/reference/pulls#get-a-pull-request>`_
        :calls: `GET /repos/{owner}/{repo}/issues/{pull_number} <https://docs.github.com/en/rest/reference/pulls#get-a-pull-request>`_
        """
        pass

    def move(self, position: str, column: github.ProjectColumn.ProjectColumn | int) -> bool:
        """
        :calls: `POST /projects/columns/cards/{card_id}/moves <https://docs.github.com/en/rest/reference/projects#cards>`_
        """
        pass

    def delete(self) -> bool:
        """
        :calls: `DELETE /projects/columns/cards/{card_id} <https://docs.github.com/en/rest/reference/projects#cards>`_
        """
        pass

    def edit(self, note: Opt[str]=NotSet, archived: Opt[bool]=NotSet) -> None:
        """
        :calls: `PATCH /projects/columns/cards/{card_id} <https://docs.github.com/en/rest/reference/projects#cards>`_
        """
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass