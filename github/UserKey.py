from __future__ import annotations
from datetime import datetime
from typing import Any
from github.GithubObject import Attribute, CompletableGithubObject, NotSet

class UserKey(CompletableGithubObject):
    """
    This class represents UserKeys.

    The reference can be found here
    https://docs.github.com/en/rest/reference/users#keys

    The OpenAPI schema can be found at

    - /components/schemas/key
    - /components/schemas/key-simple

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'id': self._id.value, 'title': self._title.value})

    @property
    def created_at(self) -> datetime:
        pass

    @property
    def id(self) -> int:
        pass

    @property
    def key(self) -> str:
        pass

    @property
    def last_used(self) -> datetime:
        pass

    @property
    def read_only(self) -> bool:
        pass

    @property
    def title(self) -> str:
        pass

    @property
    def url(self) -> str:
        pass

    @property
    def verified(self) -> bool:
        pass

    def delete(self) -> None:
        """
        :calls: `DELETE /user/keys/{key_id} <https://docs.github.com/en/rest/reference/users#get-a-public-ssh-key-for-the-authenticated-user>`_
        :rtype: None
        """
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass