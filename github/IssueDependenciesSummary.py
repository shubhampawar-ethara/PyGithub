from __future__ import annotations
from typing import Any
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class IssueDependenciesSummary(NonCompletableGithubObject):
    """
    This class represents IssueDependenciesSummary.

    The reference can be found here
    https://docs.github.com/en/rest/issues/issues

    The OpenAPI schema can be found at

    - /components/schemas/issue-dependencies-summary

    """

    def _initAttributes(self) -> None:
        pass

    @property
    def blocked_by(self) -> int:
        pass

    @property
    def blocking(self) -> int:
        pass

    @property
    def total_blocked_by(self) -> int:
        pass

    @property
    def total_blocking(self) -> int:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass