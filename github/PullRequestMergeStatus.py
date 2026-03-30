from __future__ import annotations
from typing import Any
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class PullRequestMergeStatus(NonCompletableGithubObject):
    """
    This class represents PullRequestMergeStatuses.

    The reference can be found here
    https://docs.github.com/en/rest/reference/pulls#check-if-a-pull-request-has-been-merged

    The OpenAPI schema can be found at

    - /components/schemas/pull-request-merge-result

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'sha': self._sha.value, 'merged': self._merged.value})

    @property
    def merged(self) -> bool:
        pass

    @property
    def message(self) -> str:
        pass

    @property
    def sha(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass