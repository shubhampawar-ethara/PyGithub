from __future__ import annotations
from datetime import datetime
from typing import Any
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class GitCommitVerification(NonCompletableGithubObject):
    """
    This class represents commit verifications.

    The reference can be found here
    https://docs.github.com/en/rest/commits/commits

    The OpenAPI schema can be found at

    - /components/schemas/file-commit/properties/commit/properties/verification
    - /components/schemas/git-commit/properties/verification
    - /components/schemas/verification

    """

    def _initAttributes(self) -> None:
        pass

    @property
    def payload(self) -> str:
        pass

    @property
    def reason(self) -> str:
        pass

    @property
    def signature(self) -> str:
        pass

    @property
    def verified(self) -> bool:
        pass

    @property
    def verified_at(self) -> datetime:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass