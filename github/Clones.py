from __future__ import annotations
from typing import TYPE_CHECKING, Any
import github.Traffic
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet
if TYPE_CHECKING:
    from github.Traffic import Traffic

class Clones(NonCompletableGithubObject):
    """
    This class represents the total number of clones and breakdown per day or week for a GitHub repository.

    The reference can be found here
    https://docs.github.com/en/rest/metrics/traffic#get-repository-clones

    The OpenAPI schema can be found at

    - /components/schemas/clone-traffic

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'count': self._count.value, 'uniques': self._uniques.value})

    @property
    def clones(self) -> list[Traffic]:
        pass

    @property
    def count(self) -> int:
        pass

    @property
    def uniques(self) -> int:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass