from __future__ import annotations
from collections.abc import Iterator
from datetime import datetime
from typing import Any
import github.NamedUser
import github.Organization
from github.GithubObject import Attribute, CompletableGithubObject, NotSet

class GitReleaseAsset(CompletableGithubObject):
    """
    This class represents GitReleaseAssets.

    The reference can be found here
    https://docs.github.com/en/rest/reference/repos#releases

    The OpenAPI schema can be found at

    - /components/schemas/release-asset

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'url': self.url})

    @property
    def browser_download_url(self) -> str:
        pass

    @property
    def content_type(self) -> str:
        pass

    @property
    def created_at(self) -> datetime:
        pass

    @property
    def digest(self) -> str | None:
        pass

    @property
    def download_count(self) -> int:
        pass

    @property
    def id(self) -> int:
        pass

    @property
    def label(self) -> str:
        pass

    @property
    def name(self) -> str:
        pass

    @property
    def node_id(self) -> str:
        pass

    @property
    def size(self) -> int:
        pass

    @property
    def state(self) -> str:
        pass

    @property
    def updated_at(self) -> datetime:
        pass

    @property
    def uploader(self) -> github.NamedUser.NamedUser:
        pass

    @property
    def url(self) -> str:
        pass

    def delete_asset(self) -> bool:
        """
        Delete asset from the release.
        """
        pass

    def download_asset(self, path: None | str=None, chunk_size: int | None=1) -> tuple[int, dict[str, Any], Iterator] | None:
        """
        Download asset to the path or return an iterator for the stream.
        """
        pass

    def update_asset(self, name: str, label: str='') -> GitReleaseAsset:
        """
        Update asset metadata.
        """
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass