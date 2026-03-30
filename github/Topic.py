from __future__ import annotations
from datetime import datetime
from typing import Any
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class Topic(NonCompletableGithubObject):
    """
    This class represents topics as used by https://github.com/topics. The object reference can be found here https://docs.github.com/en/rest/reference/search#search-topics

    The OpenAPI schema can be found at

    - /components/schemas/topic-search-result-item

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'name': self._name.value})

    @property
    def aliases(self) -> list[dict[str, Any]]:
        pass

    @property
    def created_at(self) -> datetime:
        pass

    @property
    def created_by(self) -> str:
        pass

    @property
    def curated(self) -> bool:
        pass

    @property
    def description(self) -> str:
        pass

    @property
    def display_name(self) -> str:
        pass

    @property
    def featured(self) -> bool:
        pass

    @property
    def logo_url(self) -> str:
        pass

    @property
    def name(self) -> str:
        pass

    @property
    def related(self) -> list[dict[str, Any]]:
        pass

    @property
    def released(self) -> str:
        pass

    @property
    def repository_count(self) -> int:
        pass

    @property
    def score(self) -> float:
        pass

    @property
    def short_description(self) -> str:
        pass

    @property
    def text_matches(self) -> dict[str, Any]:
        pass

    @property
    def updated_at(self) -> datetime:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass