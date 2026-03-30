from __future__ import annotations
from typing import Any
import github.CommitStatus
import github.Repository
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class CommitCombinedStatus(NonCompletableGithubObject):
    """
    This class represents CommitCombinedStatuses.

    The reference can be found here
    https://docs.github.com/en/rest/reference/repos#statuses

    The OpenAPI schema can be found at

    - /components/schemas/combined-commit-status

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'sha': self._sha.value, 'state': self._state.value})

    @property
    def commit_url(self) -> str:
        pass

    @property
    def repository(self) -> github.Repository.Repository:
        pass

    @property
    def sha(self) -> str:
        pass

    @property
    def state(self) -> str:
        pass

    @property
    def statuses(self) -> list[github.CommitStatus.CommitStatus]:
        pass

    @property
    def total_count(self) -> int:
        pass

    @property
    def url(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass