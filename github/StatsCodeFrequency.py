from __future__ import annotations
from datetime import datetime
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class StatsCodeFrequency(NonCompletableGithubObject):
    """
    This class represents statistics of StatsCodeFrequencies.

    The reference can be found here
    https://docs.github.com/en/rest/metrics/statistics?apiVersion=2022-11-28#get-the-weekly-commit-activity

    The OpenAPI schema can be found at

    - /components/schemas/code-frequency-stat

    """

    def _initAttributes(self) -> None:
        pass

    @property
    def additions(self) -> int:
        pass

    @property
    def deletions(self) -> int:
        pass

    @property
    def week(self) -> datetime:
        pass

    def _useAttributes(self, attributes: tuple[int, int, int]) -> None:
        pass