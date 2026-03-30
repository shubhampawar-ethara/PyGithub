from __future__ import annotations
from typing import Any
from github import Consts
from github.GithubObject import Attribute, CompletableGithubObject, NotSet

class SourceImport(CompletableGithubObject):
    """
    This class represents SourceImports.

    The reference can be found here
    https://docs.github.com/en/rest/reference/migrations#source-imports

    The OpenAPI schema can be found at

    - /components/schemas/import

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'vcs_url': self._vcs_url.value, 'repository_url': self._repository_url.value, 'status': self._status.value, 'url': self._url.value})

    @property
    def authors_count(self) -> int:
        pass

    @property
    def authors_url(self) -> str:
        pass

    @property
    def commit_count(self) -> int:
        pass

    @property
    def error_message(self) -> str:
        pass

    @property
    def failed_step(self) -> str:
        pass

    @property
    def has_large_files(self) -> bool:
        pass

    @property
    def html_url(self) -> str:
        pass

    @property
    def import_percent(self) -> int:
        pass

    @property
    def large_files_count(self) -> int:
        pass

    @property
    def large_files_size(self) -> int:
        pass

    @property
    def message(self) -> str:
        pass

    @property
    def project_choices(self) -> list[dict[str, Any]]:
        pass

    @property
    def push_percent(self) -> int:
        pass

    @property
    def repository_url(self) -> str:
        pass

    @property
    def status(self) -> str:
        pass

    @property
    def status_text(self) -> str:
        pass

    @property
    def svc_root(self) -> str:
        pass

    @property
    def svn_root(self) -> str:
        pass

    @property
    def tfvc_project(self) -> str:
        pass

    @property
    def url(self) -> str:
        pass

    @property
    def use_lfs(self) -> str:
        pass

    @property
    def vcs(self) -> str:
        pass

    @property
    def vcs_url(self) -> str:
        pass

    def update(self, additional_headers: dict[str, Any] | None=None, parameters: dict[str, Any] | None=None) -> bool:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass