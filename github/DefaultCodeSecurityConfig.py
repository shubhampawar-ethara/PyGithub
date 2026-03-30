from __future__ import annotations
from typing import Any
import github.CodeSecurityConfig
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class DefaultCodeSecurityConfig(NonCompletableGithubObject):
    """
    This class represents a Default Configurations for Code Security.

    The reference can be found here
    https://docs.github.com/en/rest/code-security/configurations.

    The OpenAPI schema can be found at

    - /components/schemas/code-security-default-configurations

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'default_for_new_repos': self.default_for_new_repos})

    @property
    def configuration(self) -> github.CodeSecurityConfig.CodeSecurityConfig:
        pass

    @property
    def default_for_new_repos(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass