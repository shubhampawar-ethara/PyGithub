from __future__ import annotations
from typing import Any
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class GitignoreTemplate(NonCompletableGithubObject):
    """
    This class represents GitignoreTemplates.

    The reference can be found here
    https://docs.github.com/en/rest/reference/gitignore

    The OpenAPI schema can be found at

    - /components/schemas/gitignore-template

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'name': self._name.value})

    @property
    def name(self) -> str:
        pass

    @property
    def source(self) -> str:
        pass

    @property
    def url(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass