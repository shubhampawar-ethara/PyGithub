from __future__ import annotations
from typing import TYPE_CHECKING, Any
import github.GitTreeElement
from github.GithubObject import Attribute, CompletableGithubObject, NotSet
if TYPE_CHECKING:
    from github.GitTreeElement import GitTreeElement

class GitTree(CompletableGithubObject):
    """
    This class represents GitTrees.

    The reference can be found here
    https://docs.github.com/en/rest/reference/git#trees

    The OpenAPI schema can be found at

    - /components/schemas/commit-search-result-item/properties/commit/properties/tree
    - /components/schemas/commit/properties/commit/properties/tree
    - /components/schemas/file-commit/properties/commit/properties/tree
    - /components/schemas/git-commit/properties/tree
    - /components/schemas/git-tree

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'sha': self._sha.value})

    @property
    def _identity(self) -> str:
        pass

    @property
    def sha(self) -> str:
        pass

    @property
    def tree(self) -> list[GitTreeElement]:
        pass

    @property
    def truncated(self) -> bool:
        pass

    @property
    def url(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass