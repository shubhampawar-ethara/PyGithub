from __future__ import annotations
from decimal import Decimal
from typing import Any
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class CVSS(NonCompletableGithubObject):
    """
    This class represents a CVSS.

    The reference can be found here
    <https://docs.github.com/en/rest/security-advisories/global-advisories>

    """

    def _initAttributes(self) -> None:
        pass

    @property
    def score(self) -> Decimal:
        pass

    @property
    def vector_string(self) -> str:
        pass

    @property
    def version(self) -> Decimal:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass