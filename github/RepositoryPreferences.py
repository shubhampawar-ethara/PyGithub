from __future__ import annotations
from typing import TYPE_CHECKING, Any
import github.Repository
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet
if TYPE_CHECKING:
    from github.Repository import Repository

class RepositoryPreferences(NonCompletableGithubObject):
    """
    This class represents repository preferences.

    The reference can be found here
    https://docs.github.com/en/free-pro-team@latest/rest/reference/checks#update-repository-preferences-for-check-suites

    The OpenAPI schema can be found at

    - /components/schemas/check-suite-preference

    """

    def _initAttributes(self) -> None:
        pass

    @property
    def preferences(self) -> dict[str, list[dict[str, bool | int]]]:
        pass

    @property
    def repository(self) -> Repository:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass