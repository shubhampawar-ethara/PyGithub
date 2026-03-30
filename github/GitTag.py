from __future__ import annotations
from typing import TYPE_CHECKING, Any
import github.GitAuthor
import github.GitCommitVerification
import github.GithubObject
import github.GitObject
import github.GitTreeElement
from github.GithubObject import Attribute, CompletableGithubObject, NotSet
if TYPE_CHECKING:
    from github.GitAuthor import GitAuthor
    from github.GitCommitVerification import GitCommitVerification
    from github.GitObject import GitObject

class GitTag(CompletableGithubObject):
    """
    This class represents GitTags.

    The reference can be found here
    https://docs.github.com/en/rest/reference/git#tags

    The OpenAPI schema can be found at

    - /components/schemas/git-tag

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'sha': self._sha.value, 'tag': self._tag.value})

    @property
    def message(self) -> str:
        pass

    @property
    def node_id(self) -> str:
        pass

    @property
    def object(self) -> GitObject:
        pass

    @property
    def sha(self) -> str:
        pass

    @property
    def tag(self) -> str:
        pass

    @property
    def tagger(self) -> GitAuthor:
        pass

    @property
    def url(self) -> str:
        pass

    @property
    def verification(self) -> GitCommitVerification:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass