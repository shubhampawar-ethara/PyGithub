from __future__ import annotations
from typing import Any
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class Plan(NonCompletableGithubObject):
    """
    This class represents Plans.

    The OpenAPI schema can be found at

    - /components/schemas/organization-full/properties/plan
    - /components/schemas/private-user/properties/plan
    - /components/schemas/public-user/properties/plan
    - /components/schemas/team-organization/properties/plan

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'name': self._name.value})

    @property
    def collaborators(self) -> int:
        pass

    @property
    def filled_seats(self) -> int:
        pass

    @property
    def name(self) -> str:
        pass

    @property
    def private_repos(self) -> int:
        pass

    @property
    def seats(self) -> int:
        pass

    @property
    def space(self) -> int:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass