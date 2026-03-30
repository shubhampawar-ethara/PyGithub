from __future__ import annotations
from datetime import datetime
from typing import TYPE_CHECKING, Any
import github.AuthorizationApplication
import github.GithubObject
from github.GithubObject import Attribute, NotSet, Opt, _NotSetType
if TYPE_CHECKING:
    from github.AuthorizationApplication import AuthorizationApplication

class Authorization(github.GithubObject.CompletableGithubObject):
    """
    This class represents Authorizations.

    The reference can be found here
    https://docs.github.com/en/enterprise-server@3.0/rest/reference/oauth-authorizations

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'scopes': self._scopes.value})

    @property
    def app(self) -> AuthorizationApplication:
        pass

    @property
    def created_at(self) -> datetime:
        """
        :type: datetime.datetime
        """
        pass

    @property
    def id(self) -> int:
        pass

    @property
    def note(self) -> str | None:
        pass

    @property
    def note_url(self) -> str | None:
        pass

    @property
    def scopes(self) -> str:
        pass

    @property
    def token(self) -> str:
        pass

    @property
    def updated_at(self) -> datetime:
        pass

    @property
    def url(self) -> str:
        pass

    def delete(self) -> None:
        """
        :calls: `DELETE /authorizations/{id} <https://docs.github.com/en/developers/apps/authorizing-oauth-apps>`_
        """
        pass

    def edit(self, scopes: Opt[list[str]]=NotSet, add_scopes: Opt[list[str]]=NotSet, remove_scopes: Opt[list[str]]=NotSet, note: Opt[str]=NotSet, note_url: Opt[str]=NotSet) -> None:
        """
        :calls: `PATCH /authorizations/{id} <https://docs.github.com/en/developers/apps/authorizing-oauth-apps>`_
        :param scopes: list of string
        :param add_scopes: list of string
        :param remove_scopes: list of string
        :param note: string
        :param note_url: string
        :rtype: None
        """
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass