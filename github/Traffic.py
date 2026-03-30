from __future__ import annotations
from datetime import datetime
from typing import Any
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class Traffic(NonCompletableGithubObject):
    """
    This class represents traffic information at a specific point in time.

    The reference can be found here
    https://docs.github.com/en/rest/metrics/traffic

    The OpenAPI schema can be found at

    - /components/schemas/traffic

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'timestamp': self._timestamp.value, 'count': self._count.value, 'uniques': self._uniques.value})

    @property
    def count(self) -> int:
        pass

    @property
    def timestamp(self) -> datetime:
        pass

    @property
    def uniques(self) -> int:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass