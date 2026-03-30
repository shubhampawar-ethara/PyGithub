from __future__ import annotations
from typing import Any
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class Path(NonCompletableGithubObject):
    """
    This class represents a popular Path for a GitHub repository.

    The reference can be found here
    https://docs.github.com/en/rest/reference/repos#traffic

    The OpenAPI schema can be found at

    - /components/schemas/content-traffic

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'path': self._path.value, 'title': self._title.value, 'count': self._count.value, 'uniques': self._uniques.value})

    @property
    def count(self) -> int:
        pass

    @property
    def path(self) -> str:
        pass

    @property
    def title(self) -> str:
        pass

    @property
    def uniques(self) -> int:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass