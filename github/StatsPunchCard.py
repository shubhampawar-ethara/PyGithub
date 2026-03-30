from __future__ import annotations
from typing import Any
import github.GithubObject
import github.NamedUser

class StatsPunchCard(github.GithubObject.NonCompletableGithubObject):
    """
    This class represents StatsPunchCards.

    The reference can be found here
    https://docs.github.com/en/rest/reference/repos#get-the-hourly-commit-count-for-each-day

    The OpenAPI schema can be found at

    - /components/schemas/code-frequency-stat

    """
    _dict: dict[tuple[int, int], int]

    def _initAttributes(self) -> None:
        pass

    def get(self, day: int, hour: int) -> int:
        """
        Get a specific element.
        """
        pass

    def _useAttributes(self, attributes: Any) -> None:
        pass