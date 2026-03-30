from __future__ import annotations
from typing import Any
import github.SelfHostedActionsRunner
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class SelfHostedActionsRunnerJitConfig(NonCompletableGithubObject):
    """
    This class represents Self-hosted GitHub Actions Runners JitConfig.

    The reference can be found at
    https://docs.github.com/en/rest/actions/self-hosted-runners?apiVersion=2022-11-28#create-configuration-for-a-just-in-time-runner-for-a-repository

    The OpenAPI schema can be found at

    - /components/responses/actions_runner_jitconfig/content/"application/json"/schema

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'encoded_jit_config': self._encoded_jit_config.value})

    @property
    def encoded_jit_config(self) -> str:
        pass

    @property
    def runner(self) -> github.SelfHostedActionsRunner.SelfHostedActionsRunner:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass