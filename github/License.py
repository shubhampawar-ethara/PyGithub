from __future__ import annotations
from typing import Any
from github.GithubObject import Attribute, CompletableGithubObject, NotSet

class License(CompletableGithubObject):
    """
    This class represents Licenses.

    The reference can be found here
    https://docs.github.com/en/rest/reference/licenses

    The OpenAPI schema can be found at

    - /components/schemas/license-simple
    - /components/schemas/minimal-repository/properties/license
    - /components/schemas/nullable-license-simple

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'name': self._name.value})

    @property
    def body(self) -> str:
        pass

    @property
    def conditions(self) -> list[str]:
        pass

    @property
    def description(self) -> str:
        pass

    @property
    def html_url(self) -> str:
        pass

    @property
    def implementation(self) -> str:
        pass

    @property
    def key(self) -> str:
        pass

    @property
    def limitations(self) -> list[str]:
        pass

    @property
    def name(self) -> str:
        pass

    @property
    def node_id(self) -> str:
        pass

    @property
    def permissions(self) -> list[str]:
        pass

    @property
    def spdx_id(self) -> str:
        pass

    @property
    def url(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass