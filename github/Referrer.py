from __future__ import annotations
from typing import Any
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class Referrer(NonCompletableGithubObject):
    """
    This class represents a popylar Referrer for a GitHub repository.

    The reference can be found here
    https://docs.github.com/en/rest/reference/repos#traffic

    The OpenAPI schema can be found at

    - /components/schemas/referrer-traffic

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'referrer': self._referrer.value, 'count': self._count.value, 'uniques': self._uniques.value})

    @property
    def count(self) -> int:
        pass

    @property
    def referrer(self) -> str:
        pass

    @property
    def uniques(self) -> int:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass