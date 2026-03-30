from __future__ import annotations
from datetime import datetime
from typing import Any
from github.GithubObject import Attribute, CompletableGithubObject, NotSet

class Download(CompletableGithubObject):
    """
    This class represents Downloads.

    The reference can be found here
    https://docs.github.com/en/rest/reference/repos

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'id': self._id.value})

    @property
    def accesskeyid(self) -> str:
        pass

    @property
    def acl(self) -> str:
        pass

    @property
    def bucket(self) -> str:
        pass

    @property
    def content_type(self) -> str:
        pass

    @property
    def created_at(self) -> datetime:
        pass

    @property
    def description(self) -> str:
        pass

    @property
    def download_count(self) -> int:
        pass

    @property
    def expirationdate(self) -> datetime:
        pass

    @property
    def html_url(self) -> str:
        pass

    @property
    def id(self) -> int:
        pass

    @property
    def mime_type(self) -> str:
        pass

    @property
    def name(self) -> str:
        pass

    @property
    def path(self) -> str:
        pass

    @property
    def policy(self) -> str:
        pass

    @property
    def prefix(self) -> str:
        pass

    @property
    def redirect(self) -> bool:
        pass

    @property
    def s3_url(self) -> str:
        pass

    @property
    def signature(self) -> str:
        pass

    @property
    def size(self) -> int:
        pass

    @property
    def url(self) -> str:
        pass

    def delete(self) -> None:
        """
        :calls: `DELETE /repos/{owner}/{repo}/downloads/{id} <https://docs.github.com/en/rest/reference/repos>`_
        """
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass