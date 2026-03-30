from __future__ import annotations
from typing import Any
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class MergedUpstream(NonCompletableGithubObject):
    """
    This class represents a result of merge-upstream call.

    The OpenAPI schema can be found at

    - /components/schemas/merged-upstream

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'message': self._message.value})

    @property
    def base_branch(self) -> str:
        pass

    @property
    def merge_type(self) -> str:
        pass

    @property
    def message(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass