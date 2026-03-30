from __future__ import annotations
from datetime import datetime
from typing import Any
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class Autolink(NonCompletableGithubObject):
    """
    This class represents Repository autolinks.

    The reference can be found here
    https://docs.github.com/en/rest/repos/autolinks?apiVersion=2022-11-28

    The OpenAPI schema can be found at

    - /components/schemas/autolink

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'id': self._id.value})

    @property
    def id(self) -> int:
        pass

    @property
    def is_alphanumeric(self) -> bool:
        pass

    @property
    def key_prefix(self) -> str:
        pass

    @property
    def updated_at(self) -> datetime:
        pass

    @property
    def url_template(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass