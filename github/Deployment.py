from __future__ import annotations
from datetime import datetime
from typing import TYPE_CHECKING, Any
import github.Consts
import github.DeploymentStatus
import github.GithubApp
import github.NamedUser
import github.Organization
from github.GithubObject import Attribute, CompletableGithubObject, NotSet, Opt
from github.PaginatedList import PaginatedList
if TYPE_CHECKING:
    from github.GithubApp import GithubApp
    from github.NamedUser import NamedUser
    from github.Organization import Organization

class Deployment(CompletableGithubObject):
    """
    This class represents Deployments.

    The reference can be found here
    https://docs.github.com/en/rest/reference/repos#deployments

    The OpenAPI schema can be found at

    - /components/schemas/deployment
    - /components/schemas/deployment-simple

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'id': self._id.value, 'url': self._url.value})

    @property
    def created_at(self) -> datetime:
        pass

    @property
    def creator(self) -> NamedUser | Organization:
        pass

    @property
    def description(self) -> str:
        pass

    @property
    def environment(self) -> str:
        pass

    @property
    def id(self) -> int:
        pass

    @property
    def node_id(self) -> str:
        pass

    @property
    def original_environment(self) -> str:
        pass

    @property
    def payload(self) -> dict[str, Any]:
        pass

    @property
    def performed_via_github_app(self) -> GithubApp:
        pass

    @property
    def production_environment(self) -> bool:
        pass

    @property
    def ref(self) -> str:
        pass

    @property
    def repository_url(self) -> str:
        pass

    @property
    def sha(self) -> str:
        pass

    @property
    def statuses_url(self) -> str:
        pass

    @property
    def task(self) -> str:
        pass

    @property
    def transient_environment(self) -> bool:
        pass

    @property
    def updated_at(self) -> datetime | None:
        pass

    @property
    def url(self) -> str:
        pass

    def get_statuses(self) -> PaginatedList[github.DeploymentStatus.DeploymentStatus]:
        """
        :calls: `GET /repos/{owner}/{repo}/deployments/{deployment_id}/statuses <https://docs.github.com/en/rest/reference/repos#list-deployments>`_
        """
        pass

    def get_status(self, id_: int) -> github.DeploymentStatus.DeploymentStatus:
        """
        :calls: `GET /repos/{owner}/{repo}/deployments/{deployment_id}/statuses/{status_id}  <https://docs.github.com/en/rest/reference/repos#get-a-deployment>`_
        """
        pass

    def create_status(self, state: str, target_url: Opt[str]=NotSet, description: Opt[str]=NotSet, environment: Opt[str]=NotSet, environment_url: Opt[str]=NotSet, auto_inactive: Opt[bool]=NotSet) -> github.DeploymentStatus.DeploymentStatus:
        """
        :calls: `POST /repos/{owner}/{repo}/deployments/{deployment_id}/statuses <https://docs.github.com/en/rest/reference/repos#create-a-deployment-status>`_
        """
        pass

    @staticmethod
    def _get_accept_header() -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass