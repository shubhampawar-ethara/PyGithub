from __future__ import annotations
from typing import Any
from github.GithubObject import Attribute, CompletableGithubObject, NotSet

class CWE(CompletableGithubObject):
    """
    This class represents a CWE.

    The reference can be found here
    https://docs.github.com/en/rest/security-advisories/repository-advisories

    """

    def _initAttributes(self) -> None:
        pass

    @property
    def cwe_id(self) -> str:
        pass

    @property
    def name(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass