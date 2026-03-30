from __future__ import annotations
from datetime import datetime
from typing import TYPE_CHECKING, Any
import github.NamedUser
import github.PaginatedList
import github.Repository
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet
if TYPE_CHECKING:
    from github.NamedUser import NamedUser
    from github.Repository import Repository

class InstallationAuthorization(NonCompletableGithubObject):
    """
    This class represents InstallationAuthorizations.

    The OpenAPI schema can be found at

    - /components/schemas/installation-token

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'expires_at': self._expires_at.value})

    @property
    def expires_at(self) -> datetime:
        pass

    @property
    def has_multiple_single_files(self) -> bool:
        pass

    @property
    def on_behalf_of(self) -> NamedUser:
        pass

    @property
    def permissions(self) -> dict:
        pass

    @property
    def repositories(self) -> list[Repository]:
        pass

    @property
    def repository_selection(self) -> str:
        pass

    @property
    def single_file(self) -> str:
        pass

    @property
    def single_file_paths(self) -> list[str]:
        pass

    @property
    def token(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass