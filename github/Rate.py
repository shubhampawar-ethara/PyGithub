from __future__ import annotations
from datetime import datetime
from typing import Any
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class Rate(NonCompletableGithubObject):
    """
    This class represents Rates.

    The reference can be found here
    https://docs.github.com/en/rest/reference/rate-limit

    The OpenAPI schema can be found at

    - /components/schemas/rate-limit

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'limit': self._limit.value, 'remaining': self._remaining.value, 'reset': self._reset.value})

    @property
    def limit(self) -> int:
        pass

    @property
    def remaining(self) -> int:
        pass

    @property
    def reset(self) -> datetime:
        pass

    @property
    def used(self) -> int:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass