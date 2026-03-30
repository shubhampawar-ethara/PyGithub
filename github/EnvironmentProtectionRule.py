from __future__ import annotations
from typing import TYPE_CHECKING, Any
import github.EnvironmentProtectionRuleReviewer
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet
if TYPE_CHECKING:
    from github.EnvironmentProtectionRuleReviewer import EnvironmentProtectionRuleReviewer

class EnvironmentProtectionRule(NonCompletableGithubObject):
    """
    This class represents a protection rule for an environment.

    The reference can be found here
    https://docs.github.com/en/rest/reference/deployments#environments

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'id': self._id.value})

    @property
    def id(self) -> int:
        pass

    @property
    def node_id(self) -> str:
        pass

    @property
    def prevent_self_review(self) -> bool:
        pass

    @property
    def reviewers(self) -> list[EnvironmentProtectionRuleReviewer]:
        pass

    @property
    def type(self) -> str:
        pass

    @property
    def wait_timer(self) -> int:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass