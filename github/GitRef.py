from __future__ import annotations
from typing import TYPE_CHECKING, Any
import github.GithubObject
import github.GitObject
from github.GithubObject import Attribute, CompletableGithubObject, NotSet, Opt, is_optional
if TYPE_CHECKING:
    from github.GitObject import GitObject

class GitRef(CompletableGithubObject):
    """
    This class represents GitRefs.

    The reference can be found here
    https://docs.github.com/en/rest/reference/git#references

    The OpenAPI schema can be found at

    - /components/schemas/git-ref

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'ref': self._ref.value})

    @property
    def node_id(self) -> str:
        pass

    @property
    def object(self) -> GitObject:
        pass

    @property
    def ref(self) -> str:
        pass

    @property
    def url(self) -> str:
        pass

    def delete(self) -> None:
        """
        :calls: `DELETE /repos/{owner}/{repo}/git/refs/{ref} <https://docs.github.com/en/rest/reference/git#references>`_
        """
        pass

    def edit(self, sha: str, force: Opt[bool]=NotSet) -> None:
        """
        :calls: `PATCH /repos/{owner}/{repo}/git/refs/{ref} <https://docs.github.com/en/rest/reference/git#references>`_
        """
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass