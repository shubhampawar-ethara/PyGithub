from __future__ import annotations
from typing import TYPE_CHECKING, Any
import github.CodeSecurityConfig
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet
if TYPE_CHECKING:
    pass

class RepoCodeSecurityConfig(NonCompletableGithubObject):
    """
    This class represents Configurations for Code Security for a Repository.

    The reference can be found here
    https://docs.github.com/en/rest/code-security/configurations.

    The OpenAPI schema can be found at

    - /components/schemas/code-security-configuration-for-repository

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'configuration': self.configuration})

    @property
    def configuration(self) -> github.CodeSecurityConfig.CodeSecurityConfig:
        pass

    @property
    def status(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass