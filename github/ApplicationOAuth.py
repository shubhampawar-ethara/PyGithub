from __future__ import annotations
import urllib.parse
from typing import TYPE_CHECKING, Any
import github.AccessToken
import github.Auth
from github.Consts import DEFAULT_BASE_URL, DEFAULT_OAUTH_URL
from github.GithubException import BadCredentialsException, GithubException
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet
from github.Requester import Requester
if TYPE_CHECKING:
    from github.AccessToken import AccessToken
    from github.Auth import AppUserAuth

class ApplicationOAuth(NonCompletableGithubObject):
    """
    This class is used for identifying and authorizing users for Github Apps.

    The reference can be found at
    https://docs.github.com/en/developers/apps/building-github-apps/identifying-and-authorizing-users-for-github-apps

    """

    def __init__(self, requester: Requester, headers: dict[str, Any], attributes: Any) -> None:
        requester = requester.withAuth(auth=None)
        super().__init__(requester, headers, attributes)

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'client_id': self._client_id.value})

    @property
    def client_id(self) -> str:
        pass

    @property
    def client_secret(self) -> str:
        pass

    def get_oauth_url(self, path: str) -> str:
        pass

    def get_login_url(self, redirect_uri: str | None=None, state: str | None=None, login: str | None=None) -> str:
        """
        Return the URL you need to redirect a user to in order to authorize your App.
        """
        pass

    def get_access_token(self, code: str, state: str | None=None) -> AccessToken:
        """
        :calls: `POST /login/oauth/access_token <https://docs.github.com/en/developers/apps/identifying-and-authorizing-users-for-github-apps>`_
        """
        pass

    def get_app_user_auth(self, token: AccessToken) -> AppUserAuth:
        pass

    def refresh_access_token(self, refresh_token: str) -> AccessToken:
        """
        :calls: `POST /login/oauth/access_token <https://docs.github.com/en/developers/apps/identifying-and-authorizing-users-for-github-apps>`_
        :param refresh_token: string
        """
        pass

    @staticmethod
    def _checkError(headers: dict[str, Any], data: Any) -> tuple[dict[str, Any], Any]:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass