from __future__ import annotations
from typing import Any
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class SubIssueSummary(NonCompletableGithubObject):
    """
    This class represents SubIssueSummary.

    The reference can be found here
    https://docs.github.com/en/rest/issues/issues

    The OpenAPI schema can be found at

    - /components/schemas/sub-issues-summary

    """

    def _initAttributes(self) -> None:
        pass

    @property
    def completed(self) -> int:
        pass

    @property
    def percent_completed(self) -> int:
        pass

    @property
    def total(self) -> int:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass