from __future__ import annotations
import base64
from datetime import datetime
from typing import TYPE_CHECKING, Any
import github.GitCommit
import github.GithubObject
import github.License
import github.Repository
from github.GithubObject import Attribute, CompletableGithubObject, NotSet, _ValuedAttribute
if TYPE_CHECKING:
    from github.GitCommit import GitCommit
    from github.License import License
    from github.Repository import Repository

class ContentFile(CompletableGithubObject):
    """
    This class represents ContentFiles.

    The reference can be found here
    https://docs.github.com/en/rest/reference/repos#contents

    The OpenAPI schema can be found at

    - /components/schemas/content-directory
    - /components/schemas/content-file
    - /components/schemas/content-submodule
    - /components/schemas/content-symlink
    - /components/schemas/file-commit
    - /components/schemas/license-content

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'path': self._path.value})

    @property
    def _links(self) -> dict[str, Any]:
        pass

    @property
    def commit(self) -> GitCommit:
        pass

    @property
    def content(self) -> str:
        pass

    @property
    def decoded_content(self) -> bytes:
        pass

    @property
    def download_url(self) -> str:
        pass

    @property
    def encoding(self) -> str:
        pass

    @property
    def file_size(self) -> int:
        pass

    @property
    def git_url(self) -> str:
        pass

    @property
    def html_url(self) -> str:
        pass

    @property
    def language(self) -> str:
        pass

    @property
    def last_modified_at(self) -> datetime:
        pass

    @property
    def license(self) -> License:
        pass

    @property
    def line_numbers(self) -> list[str]:
        pass

    @property
    def name(self) -> str:
        pass

    @property
    def path(self) -> str:
        pass

    @property
    def repository(self) -> Repository:
        pass

    @property
    def sha(self) -> str:
        pass

    @property
    def size(self) -> int:
        pass

    @property
    def submodule_git_url(self) -> str:
        pass

    @property
    def target(self) -> str:
        pass

    @property
    def text_matches(self) -> str:
        pass

    @property
    def type(self) -> str:
        pass

    @property
    def url(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass

class ContentFileSearchResult(ContentFile):
    """
    This class represents ContentFileSearchResult.

    The reference can be found here
    https://docs.github.com/en/rest/reference/search#search-code

    The OpenAPI schema can be found at

    - /components/schemas/code-search-result-item

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'path': self._path.value})

    @property
    def score(self) -> float:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass