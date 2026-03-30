from __future__ import annotations
from datetime import datetime
from typing import TYPE_CHECKING, Any
import github.Repository
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet
if TYPE_CHECKING:
    from github.Repository import Repository

class SelfHostedActionsRunnerToken(NonCompletableGithubObject):
    """
    This class represents Self-hosted GitHub Actions Runners Token.

    The reference can be found at
    https://docs.github.com/en/free-pro-team@latest/rest/reference/actions#self-hosted-runners

    The OpenAPI schema can be found at

    - /components/schemas/authentication-token

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'token': self._token.value})

    @property
    def expires_at(self) -> datetime:
        pass

    @property
    def permissions(self) -> dict[str, Any]:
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
    def token(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass