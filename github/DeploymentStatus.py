from __future__ import annotations
from datetime import datetime
from typing import TYPE_CHECKING, Any
import github.GithubApp
import github.NamedUser
import github.Organization
from github.GithubObject import Attribute, CompletableGithubObject, NotSet
if TYPE_CHECKING:
    from github.GithubApp import GithubApp
    from github.NamedUser import NamedUser

class DeploymentStatus(CompletableGithubObject):
    """
    This class represents Deployment Statuses.

    The reference can be found here
    https://docs.github.com/en/rest/reference/repos#deployments

    The OpenAPI schema can be found at

    - /components/schemas/deployment-status

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'id': self._id.value, 'url': self._url.value})

    @property
    def created_at(self) -> datetime:
        pass

    @property
    def creator(self) -> NamedUser:
        pass

    @property
    def deployment_url(self) -> str:
        pass

    @property
    def description(self) -> str:
        pass

    @property
    def environment(self) -> str:
        pass

    @property
    def environment_url(self) -> str:
        pass

    @property
    def id(self) -> int:
        pass

    @property
    def log_url(self) -> str:
        pass

    @property
    def node_id(self) -> str:
        pass

    @property
    def performed_via_github_app(self) -> GithubApp:
        pass

    @property
    def repository_url(self) -> str:
        pass

    @property
    def state(self) -> str:
        pass

    @property
    def target_url(self) -> str:
        pass

    @property
    def updated_at(self) -> datetime:
        pass

    @property
    def url(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass