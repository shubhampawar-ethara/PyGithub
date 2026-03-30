from __future__ import annotations
from datetime import datetime
from typing import TYPE_CHECKING, Any
import github.GithubObject
import github.NamedUser
import github.Organization
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet
if TYPE_CHECKING:
    from github.NamedUser import NamedUser
    from github.Organization import Organization

class StatsContributor(NonCompletableGithubObject):
    """
    This class represents StatsContributors.

    The reference can be found here
    https://docs.github.com/en/rest/reference/repos#get-all-contributor-commit-activity

    The OpenAPI schema can be found at

    - /components/schemas/contributor-activity

    """

    class Week(NonCompletableGithubObject):
        """
        This class represents weekly statistics of a contributor.

        The OpenAPI schema can be found at

        - /components/schemas/contributor-activity/properties/weeks/items

        """

        def _initAttributes(self) -> None:
            pass

        @property
        def a(self) -> int:
            pass

        @property
        def c(self) -> int:
            pass

        @property
        def d(self) -> int:
            pass

        @property
        def w(self) -> datetime:
            pass

        def _useAttributes(self, attributes: dict[str, Any]) -> None:
            pass

    def _initAttributes(self) -> None:
        pass

    @property
    def author(self) -> NamedUser | Organization:
        pass

    @property
    def total(self) -> int:
        pass

    @property
    def weeks(self) -> list[Week]:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass