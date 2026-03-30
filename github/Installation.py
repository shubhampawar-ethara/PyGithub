from __future__ import annotations
from datetime import datetime
from typing import TYPE_CHECKING, Any
import github.Authorization
import github.Event
import github.Gist
import github.GithubObject
import github.Issue
import github.NamedUser
import github.Notification
import github.Organization
import github.PaginatedList
import github.Plan
import github.Repository
import github.UserKey
from github import Consts
from github.Auth import AppAuth
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet
from github.PaginatedList import PaginatedList
from github.Requester import Requester
if TYPE_CHECKING:
    from github.MainClass import Github
    from github.NamedUser import NamedUser
    from github.Organization import Organization
INTEGRATION_PREVIEW_HEADERS = {'Accept': Consts.mediaTypeIntegrationPreview}

class Installation(NonCompletableGithubObject):
    """
    This class represents Installations.

    The reference can be found here
    https://docs.github.com/en/rest/reference/apps#installations

    The OpenAPI schema can be found at

    - /components/schemas/installation

    """

    def __init__(self, requester: Requester, headers: dict[str, str | int], attributes: Any) -> None:
        super().__init__(requester, headers, attributes)
        auth = self._requester.auth if self._requester is not None else None
        if isinstance(auth, AppAuth):
            auth = auth.get_installation_auth(self.id, requester=self._requester)
            self._requester = self._requester.withAuth(auth)

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'id': self._id.value})

    @property
    def access_tokens_url(self) -> str:
        pass

    @property
    def account(self) -> NamedUser | Organization:
        pass

    @property
    def app_id(self) -> int:
        pass

    @property
    def app_slug(self) -> str:
        pass

    @property
    def client_id(self) -> str:
        pass

    @property
    def contact_email(self) -> str:
        pass

    @property
    def created_at(self) -> datetime:
        pass

    @property
    def events(self) -> list[str]:
        pass

    @property
    def has_multiple_single_files(self) -> bool:
        pass

    @property
    def html_url(self) -> str:
        pass

    @property
    def id(self) -> int:
        pass

    @property
    def permissions(self) -> dict[str, Any]:
        pass

    @property
    def repositories_url(self) -> str:
        pass

    @property
    def repository_selection(self) -> str:
        pass

    @property
    def requester(self) -> Requester:
        """
        Return my Requester object.

        For example, to make requests to API endpoints not yet supported by PyGitHub.

        """
        pass

    @property
    def single_file_name(self) -> str:
        pass

    @property
    def single_file_paths(self) -> list[str]:
        pass

    @property
    def suspended_at(self) -> datetime:
        pass

    @property
    def suspended_by(self) -> NamedUser:
        pass

    @property
    def target_id(self) -> int:
        pass

    @property
    def target_type(self) -> str:
        pass

    @property
    def updated_at(self) -> datetime:
        pass

    def get_github_for_installation(self) -> Github:
        pass

    def get_repos(self) -> PaginatedList[github.Repository.Repository]:
        """
        :calls: `GET /installation/repositories <https://docs.github.com/en/rest/reference/integrations/installations#list-repositories>`_
        """
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass