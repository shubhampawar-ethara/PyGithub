from __future__ import annotations
from typing import TYPE_CHECKING, Any
import github.Repository
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet
if TYPE_CHECKING:
    from github.Repository import Repository

class CodeSecurityConfigRepository(NonCompletableGithubObject):
    """
    This class represents CodeSecurityConfigRepository.

    The reference can be found here
    https://docs.github.com/en/rest/code-security/configurations

    The OpenAPI schema can be found at

    - /components/schemas/code-security-configuration-repositories

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.repository.__repr__()

    @property
    def repository(self) -> Repository:
        pass

    @property
    def status(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass