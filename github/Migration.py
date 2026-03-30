from __future__ import annotations
import urllib.parse
from datetime import datetime
from typing import TYPE_CHECKING, Any
import github.GithubObject
import github.NamedUser
import github.Organization
import github.PaginatedList
import github.Repository
from github import Consts
from github.GithubObject import Attribute, CompletableGithubObject, NotSet
if TYPE_CHECKING:
    from github.NamedUser import NamedUser
    from github.Organization import Organization
    from github.Repository import Repository

class Migration(CompletableGithubObject):
    """
    This class represents Migrations.

    The reference can be found here
    https://docs.github.com/en/rest/reference/migrations

    The OpenAPI schema can be found at

    - /components/schemas/migration

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'state': self._state.value, 'url': self._url.value})

    @property
    def archive_url(self) -> str:
        pass

    @property
    def created_at(self) -> datetime:
        pass

    @property
    def exclude(self) -> list[str]:
        pass

    @property
    def exclude_attachments(self) -> bool:
        pass

    @property
    def exclude_git_data(self) -> bool:
        pass

    @property
    def exclude_metadata(self) -> bool:
        pass

    @property
    def exclude_owner_projects(self) -> bool:
        pass

    @property
    def exclude_releases(self) -> bool:
        pass

    @property
    def guid(self) -> str:
        pass

    @property
    def id(self) -> int:
        pass

    @property
    def lock_repositories(self) -> bool:
        pass

    @property
    def node_id(self) -> str:
        pass

    @property
    def org_metadata_only(self) -> bool:
        pass

    @property
    def owner(self) -> NamedUser | Organization:
        pass

    @property
    def repositories(self) -> list[github.Repository.Repository]:
        pass

    @property
    def state(self) -> str:
        pass

    @property
    def updated_at(self) -> datetime:
        pass

    @property
    def url(self) -> str:
        pass

    def get_status(self) -> str:
        """
        :calls: `GET /user/migrations/{migration_id} <https://docs.github.com/en/rest/reference/migrations>`_
        """
        pass

    def get_archive_url(self) -> str:
        """
        :calls: `GET /user/migrations/{migration_id}/archive <https://docs.github.com/en/rest/reference/migrations>`_
        """
        pass

    def delete(self) -> None:
        """
        :calls: `DELETE /user/migrations/{migration_id}/archive <https://docs.github.com/en/rest/reference/migrations>`_
        """
        pass

    def unlock_repo(self, repo_name: str) -> None:
        """
        :calls: `DELETE /user/migrations/{migration_id}/repos/{repo_name}/lock <https://docs.github.com/en/rest/reference/migrations>`_
        """
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass