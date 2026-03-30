from __future__ import annotations
from datetime import datetime
from typing import Any
import github.GithubObject
import github.HookResponse
from github.GithubObject import Attribute, CompletableGithubObject, NotSet, Opt, is_optional, is_optional_list

class Hook(CompletableGithubObject):
    """
    This class represents Hooks.

    The reference can be found here
    https://docs.github.com/en/rest/reference/repos#webhooks

    The OpenAPI schema can be found at

    - /components/schemas/hook
    - /components/schemas/org-hook

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'id': self._id.value, 'url': self._url.value})

    @property
    def active(self) -> bool:
        pass

    @property
    def config(self) -> dict:
        pass

    @property
    def created_at(self) -> datetime:
        pass

    @property
    def deliveries_url(self) -> str:
        pass

    @property
    def events(self) -> list[str]:
        pass

    @property
    def id(self) -> int:
        pass

    @property
    def last_response(self) -> github.HookResponse.HookResponse:
        pass

    @property
    def name(self) -> str:
        pass

    @property
    def ping_url(self) -> str:
        pass

    @property
    def test_url(self) -> str:
        pass

    @property
    def type(self) -> str:
        pass

    @property
    def updated_at(self) -> datetime:
        pass

    @property
    def url(self) -> str:
        pass

    def delete(self) -> None:
        """
        :calls: `DELETE /repos/{owner}/{repo}/hooks/{hook_id} <https://docs.github.com/en/rest/reference/repos#webhooks>`_
        """
        pass

    def edit(self, name: str, config: dict, events: Opt[list[str]]=NotSet, add_events: Opt[list[str]]=NotSet, remove_events: Opt[list[str]]=NotSet, active: Opt[bool]=NotSet) -> None:
        """
        :calls: `PATCH /repos/{owner}/{repo}/hooks/{hook_id} <https://docs.github.com/en/rest/reference/repos#webhooks>`_
        """
        pass

    def test(self) -> None:
        """
        :calls: `POST /repos/{owner}/{repo}/hooks/{hook_id}/tests <https://docs.github.com/en/rest/reference/repos#webhooks>`_
        """
        pass

    def ping(self) -> None:
        """
        :calls: `POST /repos/{owner}/{repo}/hooks/{hook_id}/pings <https://docs.github.com/en/rest/reference/repos#webhooks>`_
        """
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass