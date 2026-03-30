from __future__ import annotations
from datetime import datetime
from typing import TYPE_CHECKING, Any
import github.GithubObject
import github.NamedUser
import github.Organization
import github.ProjectColumn
from github import Consts
from github.GithubObject import Attribute, CompletableGithubObject, NotSet, Opt
from github.PaginatedList import PaginatedList
if TYPE_CHECKING:
    from github.NamedUser import NamedUser
    from github.Organization import Organization

class Project(CompletableGithubObject):
    """
    This class represents Projects.

    The reference can be found here
    https://docs.github.com/en/rest/reference/projects

    The OpenAPI schema can be found at

    - /components/schemas/project

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'name': self._name.value})

    @property
    def body(self) -> str:
        pass

    @property
    def columns_url(self) -> str:
        pass

    @property
    def created_at(self) -> datetime:
        pass

    @property
    def creator(self) -> NamedUser | Organization:
        pass

    @property
    def html_url(self) -> str:
        pass

    @property
    def id(self) -> int:
        pass

    @property
    def name(self) -> str:
        pass

    @property
    def node_id(self) -> str:
        pass

    @property
    def number(self) -> int:
        pass

    @property
    def organization_permission(self) -> str:
        pass

    @property
    def owner_url(self) -> str:
        pass

    @property
    def private(self) -> bool:
        pass

    @property
    def state(self) -> str:
        pass

    @property
    def updated_at(self) -> datetime:
        pass

    @property
    def url(self) -> str:
        pass

    def delete(self) -> None:
        """
        :calls: `DELETE /projects/{project_id} <https://docs.github.com/en/rest/reference/projects#delete-a-project>`_
        """
        pass

    def edit(self, name: Opt[str]=NotSet, body: Opt[str]=NotSet, state: Opt[str]=NotSet, organization_permission: Opt[str]=NotSet, private: Opt[bool]=NotSet) -> None:
        """
        :calls: `PATCH /projects/{project_id} <https://docs.github.com/en/rest/reference/projects#update-a-project>`_
        """
        pass

    def get_columns(self) -> PaginatedList[github.ProjectColumn.ProjectColumn]:
        """
        :calls: `GET /projects/{project_id}/columns <https://docs.github.com/en/rest/reference/projects#list-project-columns>`_
        """
        pass

    def create_column(self, name: str) -> github.ProjectColumn.ProjectColumn:
        """
        calls: `POST /projects/{project_id}/columns <https://docs.github.com/en/rest/reference/projects#create-a-project-column>`_
        """
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass