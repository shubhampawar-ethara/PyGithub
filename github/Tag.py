from __future__ import annotations
from typing import TYPE_CHECKING, Any
import github.Commit
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet
if TYPE_CHECKING:
    from github.Commit import Commit

class Tag(NonCompletableGithubObject):
    """
    This class represents Tags.

    The reference can be found here
    https://docs.github.com/en/rest/reference/repos#list-repository-tags

    The OpenAPI schema can be found at

    - /components/schemas/tag

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'name': self._name.value, 'commit': self._commit.value})

    @property
    def commit(self) -> Commit:
        pass

    @property
    def name(self) -> str:
        pass

    @property
    def node_id(self) -> str:
        pass

    @property
    def tarball_url(self) -> str:
        pass

    @property
    def zipball_url(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass