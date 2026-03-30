from __future__ import annotations
from datetime import datetime
from typing import TYPE_CHECKING, Any
import github.GitAuthor
import github.GitCommitVerification
import github.GitTree
from github.GithubObject import Attribute, CompletableGithubObject, NotSet, is_defined, is_undefined
if TYPE_CHECKING:
    from github.GitAuthor import GitAuthor
    from github.GitCommitVerification import GitCommitVerification
    from github.GitTree import GitTree

class GitCommit(CompletableGithubObject):
    """
    This class represents GitCommits.

    The reference can be found here
    https://docs.github.com/en/rest/reference/git#commits

    The OpenAPI schema can be found at

    - /components/schemas/commit-search-result-item/properties/commit
    - /components/schemas/commit/properties/commit
    - /components/schemas/file-commit/properties/commit
    - /components/schemas/file-commit/properties/commit/properties/parents/items
    - /components/schemas/git-commit
    - /components/schemas/git-commit/properties/parents/items
    - /components/schemas/nullable-simple-commit
    - /components/schemas/simple-commit

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'sha': self._sha.value})

    @property
    def _identity(self) -> str:
        pass

    @property
    def author(self) -> GitAuthor:
        pass

    @property
    def comment_count(self) -> int:
        pass

    @property
    def committer(self) -> GitAuthor:
        pass

    @property
    def html_url(self) -> str:
        pass

    @property
    def id(self) -> str:
        pass

    @property
    def message(self) -> str:
        pass

    @property
    def node_id(self) -> str:
        pass

    @property
    def parents(self) -> list[GitCommit]:
        pass

    @property
    def sha(self) -> str:
        pass

    @property
    def timestamp(self) -> datetime:
        pass

    @property
    def tree(self) -> GitTree:
        pass

    @property
    def tree_id(self) -> str:
        pass

    @property
    def url(self) -> str:
        pass

    @property
    def verification(self) -> GitCommitVerification:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass