from __future__ import annotations
import urllib.parse
from datetime import datetime
from os.path import basename
from typing import Any, BinaryIO
from typing_extensions import deprecated
import github.GitReleaseAsset
import github.NamedUser
from github.GithubObject import Attribute, CompletableGithubObject, NotSet, Opt, is_optional
from github.PaginatedList import PaginatedList
from . import Consts

class GitRelease(CompletableGithubObject):
    """
    This class represents GitReleases.

    The reference can be found here
    https://docs.github.com/en/rest/reference/repos#releases

    The OpenAPI schema can be found at

    - /components/schemas/release

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'name': self._name.value})

    @property
    def assets(self) -> list[github.GitReleaseAsset.GitReleaseAsset]:
        pass

    @property
    def assets_url(self) -> str:
        pass

    @property
    def author(self) -> github.NamedUser.NamedUser:
        pass

    @property
    def body(self) -> str:
        pass

    @property
    def body_html(self) -> str:
        pass

    @property
    def body_text(self) -> str:
        pass

    @property
    def created_at(self) -> datetime:
        pass

    @property
    def discussion_url(self) -> str:
        pass

    @property
    def documentation_url(self) -> str:
        pass

    @property
    def draft(self) -> bool:
        pass

    @property
    def html_url(self) -> str:
        pass

    @property
    def id(self) -> int:
        pass

    @property
    def immutable(self) -> bool:
        pass

    @property
    def mentions_count(self) -> int:
        pass

    @property
    def message(self) -> str:
        pass

    @property
    def name(self) -> str:
        pass

    @property
    def node_id(self) -> str:
        pass

    @property
    def prerelease(self) -> bool:
        pass

    @property
    def published_at(self) -> datetime:
        pass

    @property
    def reactions(self) -> dict[str, Any]:
        pass

    @property
    def status(self) -> str:
        pass

    @property
    def tag_name(self) -> str:
        pass

    @property
    def tarball_url(self) -> str:
        pass

    @property
    def target_commitish(self) -> str:
        pass

    @property
    @deprecated('Use name instead')
    def title(self) -> str:
        pass

    @property
    def updated_at(self) -> datetime:
        pass

    @property
    def upload_url(self) -> str:
        pass

    @property
    def url(self) -> str:
        pass

    @property
    def zipball_url(self) -> str:
        pass

    def delete_release(self) -> None:
        """
        :calls: `DELETE /repos/{owner}/{repo}/releases/{release_id} <https://docs.github.com/en/rest/releases/releases?apiVersion=2022-11-28#delete-a-release>`_
        """
        pass

    def update_release(self, name: str, message: str, draft: bool=False, prerelease: bool=False, tag_name: Opt[str]=NotSet, target_commitish: Opt[str]=NotSet, make_latest: Opt[str]=NotSet, discussion_category_name: Opt[str]=NotSet) -> GitRelease:
        """
        :calls: `PATCH /repos/{owner}/{repo}/releases/{release_id} <https://docs.github.com/en/rest/releases/releases?apiVersion=2022-11-28#update-a-release>`_
        """
        pass

    def upload_asset(self, path: str, label: str='', content_type: Opt[str]=NotSet, name: Opt[str]=NotSet) -> github.GitReleaseAsset.GitReleaseAsset:
        """
        :calls: `POST /repos/{owner}/{repo}/releases/{release_id}/assets <https://docs.github.com/en/rest/releases/assets?apiVersion=2022-11-28#upload-a-release-assett>`__
        """
        pass

    def upload_asset_from_memory(self, file_like: BinaryIO, file_size: int, name: str, content_type: Opt[str]=NotSet, label: str='') -> github.GitReleaseAsset.GitReleaseAsset:
        """
        Uploads an asset.

        Unlike ``upload_asset()`` this method allows you to pass in a file-like object to upload.
        Note that this method is more strict and requires you to specify the ``name``, since there's no file name to infer these from.
        :calls: `POST /repos/{owner}/{repo}/releases/{release_id}/assets <https://docs.github.com/en/rest/reference/repos#upload-a-release-asset>`__
        :param file_like: binary file-like object, such as those returned by ``open("file_name", "rb")``. At the very minimum, this object must implement ``read()``.
        :param file_size: int, size in bytes of ``file_like``

        """
        pass

    def get_assets(self) -> PaginatedList[github.GitReleaseAsset.GitReleaseAsset]:
        """
        :calls: `GET /repos/{owner}/{repo}/releases/{release_id}/assets <https://docs.github.com/en/rest/releases/assets?apiVersion=2022-11-28#get-a-release-asset>`_
        """
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass