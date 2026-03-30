from __future__ import annotations
from typing import TYPE_CHECKING, Any
import github.Rate
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet
if TYPE_CHECKING:
    from github.Rate import Rate

class RateLimit(NonCompletableGithubObject):
    """
    This class represents RateLimits.

    The reference can be found here
    https://docs.github.com/en/rest/reference/rate-limit

    The OpenAPI schema can be found at

    - /components/schemas/rate-limit-overview/properties/resources

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'core': self._core.value})

    @property
    def actions_runner_registration(self) -> Rate:
        """
        Rate limit for registering self-hosted runners in GitHub Actions.
        """
        pass

    @property
    def code_scanning_autofix(self) -> Rate:
        pass

    @property
    def code_scanning_upload(self) -> Rate:
        """
        Rate limit for uploading SARIF results to code scanning.
        """
        pass

    @property
    def code_search(self) -> Rate:
        """
        Rate limit for the REST API for searching code.
        """
        pass

    @property
    def core(self) -> Rate:
        """
        Rate limit for the non-search-related API.
        """
        pass

    @property
    def dependency_sbom(self) -> Rate:
        pass

    @property
    def dependency_snapshots(self) -> Rate:
        """
        Rate limit for submitting snapshots to the dependency graph.
        """
        pass

    @property
    def graphql(self) -> Rate:
        """
        (Experimental) Rate limit for GraphQL API, use with caution.
        """
        pass

    @property
    def integration_manifest(self) -> Rate:
        """
        Rate limit for POST /app-manifests/{code}/conversions operation.
        """
        pass

    @property
    def scim(self) -> github.Rate.Rate:
        pass

    @property
    def search(self) -> Rate:
        """
        Rate limit for the Search API.
        """
        pass

    @property
    def source_import(self) -> github.Rate.Rate:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass