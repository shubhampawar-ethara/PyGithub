from __future__ import annotations
from typing import TYPE_CHECKING, Any
import github.NamedUser
import github.Organization
import github.Repository
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet
if TYPE_CHECKING:
    from github.NamedUser import NamedUser
    from github.Repository import Repository

class PullRequestPart(NonCompletableGithubObject):
    """
    This class represents PullRequestParts.

    The OpenAPI schema can be found at

    - /components/schemas/pull-request-minimal/properties/base
    - /components/schemas/pull-request-minimal/properties/head
    - /components/schemas/pull-request-simple/properties/base
    - /components/schemas/pull-request-simple/properties/head
    - /components/schemas/pull-request/properties/base
    - /components/schemas/pull-request/properties/head

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'sha': self._sha.value})

    @property
    def label(self) -> str:
        pass

    @property
    def ref(self) -> str:
        pass

    @property
    def repo(self) -> Repository:
        pass

    @property
    def sha(self) -> str:
        pass

    @property
    def user(self) -> NamedUser:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass