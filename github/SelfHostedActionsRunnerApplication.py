from __future__ import annotations
from typing import Any
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class SelfHostedActionsRunnerApplication(NonCompletableGithubObject):
    """
    This class represents Self-hosted GitHub Actions Runners Applications.

    The reference can be found at
    https://docs.github.com/en/free-pro-team@latest/rest/reference/actions#self-hosted-runners

    The OpenAPI schema can be found at

    - /components/schemas/runner-application

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'os': self._os.value})

    @property
    def architecture(self) -> str:
        pass

    @property
    def download_url(self) -> str:
        pass

    @property
    def filename(self) -> str:
        pass

    @property
    def os(self) -> str:
        pass

    @property
    def sha256_checksum(self) -> str:
        pass

    @property
    def temp_download_token(self) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass