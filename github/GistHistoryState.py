from __future__ import annotations
from datetime import datetime
from typing import Any
import github.CommitStats
import github.Gist
import github.GithubObject
import github.NamedUser
import github.Organization
from github.GistFile import GistFile
from github.GithubObject import Attribute, CompletableGithubObject, NotSet

class GistHistoryState(CompletableGithubObject):
    """
    This class represents GistHistoryStates.

    The OpenAPI schema can be found at

    - /components/schemas/gist-history

    """

    def _initAttributes(self) -> None:
        pass

    @property
    def change_status(self) -> github.CommitStats.CommitStats:
        pass

    @property
    def comments(self) -> int:
        pass

    @property
    def comments_url(self) -> str:
        pass

    @property
    def commits_url(self) -> str:
        pass

    @property
    def committed_at(self) -> datetime:
        pass

    @property
    def created_at(self) -> datetime:
        pass

    @property
    def description(self) -> str:
        pass

    @property
    def files(self) -> dict[str, GistFile]:
        pass

    @property
    def forks(self) -> list[github.Gist.Gist]:
        pass

    @property
    def forks_url(self) -> str:
        pass

    @property
    def git_pull_url(self) -> str:
        pass

    @property
    def git_push_url(self) -> str:
        pass

    @property
    def history(self) -> list[GistHistoryState]:
        pass

    @property
    def html_url(self) -> str:
        pass

    @property
    def id(self) -> str:
        pass

    @property
    def owner(self) -> github.NamedUser.NamedUser:
        pass

    @property
    def public(self) -> bool:
        pass

    @property
    def updated_at(self) -> datetime:
        pass

    @property
    def url(self) -> str:
        pass

    @property
    def user(self) -> github.NamedUser.NamedUser:
        pass

    @property
    def version(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass