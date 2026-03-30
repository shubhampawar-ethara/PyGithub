from __future__ import annotations
from datetime import datetime
from typing import Any
import github.GithubObject
from github.GithubObject import Attribute

class StatsCommitActivity(github.GithubObject.NonCompletableGithubObject):
    """
    This class represents StatsCommitActivities.

    The reference can be found here
    https://docs.github.com/en/rest/reference/repos#get-the-last-year-of-commit-activity

    The OpenAPI schema can be found at

    - /components/schemas/commit-activity

    """

    def _initAttributes(self) -> None:
        pass

    @property
    def days(self) -> int:
        pass

    @property
    def total(self) -> int:
        pass

    @property
    def week(self) -> datetime:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass