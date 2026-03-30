from __future__ import annotations
from typing import Any
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class StatsParticipation(NonCompletableGithubObject):
    """
    This class represents StatsParticipations.

    The reference can be found here
    https://docs.github.com/en/rest/reference/repos#get-the-weekly-commit-count

    The OpenAPI schema can be found at

    - /components/schemas/participation-stats

    """

    def _initAttributes(self) -> None:
        pass

    @property
    def all(self) -> list[int]:
        pass

    @property
    def owner(self) -> list[int]:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass