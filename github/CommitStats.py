from __future__ import annotations
from typing import Any
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class CommitStats(NonCompletableGithubObject):
    """
    This class represents CommitStats.

    The OpenAPI schema can be found at

    - /components/schemas/commit/properties/stats
    - /components/schemas/gist-history/properties/change_status

    """

    def _initAttributes(self) -> None:
        pass

    @property
    def additions(self) -> int:
        pass

    @property
    def deletions(self) -> int:
        pass

    @property
    def total(self) -> int:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass