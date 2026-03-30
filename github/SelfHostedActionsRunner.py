from __future__ import annotations
from typing import Any
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class SelfHostedActionsRunner(NonCompletableGithubObject):
    """
    This class represents Self-hosted GitHub Actions Runners.

    The reference can be found at
    https://docs.github.com/en/free-pro-team@latest/rest/reference/actions#self-hosted-runners

    The OpenAPI schema can be found at

    - /components/schemas/runner

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'name': self._name.value})

    @property
    def busy(self) -> bool:
        pass

    @property
    def ephemeral(self) -> bool:
        pass

    @property
    def id(self) -> int:
        pass

    @property
    def labels(self) -> list[dict[str, int | str]]:
        pass

    @property
    def name(self) -> str:
        pass

    @property
    def os(self) -> str:
        pass

    @property
    def runner_group_id(self) -> int:
        pass

    @property
    def status(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass