from __future__ import annotations
from typing import TYPE_CHECKING, Any
import github.CodeScanAlertInstanceLocation
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet
if TYPE_CHECKING:
    from github.CodeScanAlertInstanceLocation import CodeScanAlertInstanceLocation

class CodeScanAlertInstance(NonCompletableGithubObject):
    """
    This class represents code scanning alert instances.

    The reference can be found here
    https://docs.github.com/en/rest/reference/code-scanning.

    The OpenAPI schema can be found at

    - /components/schemas/code-scanning-alert-instance

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'ref': self.ref, 'analysis_key': self.analysis_key})

    @property
    def analysis_key(self) -> str:
        pass

    @property
    def category(self) -> str:
        pass

    @property
    def classifications(self) -> list[str]:
        pass

    @property
    def commit_sha(self) -> str:
        pass

    @property
    def environment(self) -> str:
        pass

    @property
    def html_url(self) -> str:
        pass

    @property
    def location(self) -> CodeScanAlertInstanceLocation:
        pass

    @property
    def message(self) -> dict[str, Any]:
        pass

    @property
    def ref(self) -> str:
        pass

    @property
    def state(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass