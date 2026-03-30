from __future__ import annotations
from datetime import datetime
from typing import TYPE_CHECKING, Any
import github.NamedUser
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet
if TYPE_CHECKING:
    from github.NamedUser import NamedUser

class Stargazer(NonCompletableGithubObject):
    """
    This class represents Stargazers.

    The reference can be found here
    https://docs.github.com/en/rest/reference/activity#starring

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'user': self._user.value._login.value})

    @property
    def starred_at(self) -> datetime:
        pass

    @property
    def user(self) -> NamedUser:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass