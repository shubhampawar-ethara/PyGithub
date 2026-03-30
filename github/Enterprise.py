from __future__ import annotations
from datetime import datetime
from typing import TYPE_CHECKING, Any
from typing_extensions import deprecated
import github.EnterpriseConsumedLicenses
import github.Requester
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet, is_defined, is_undefined
if TYPE_CHECKING:
    from github.EnterpriseConsumedLicenses import EnterpriseConsumedLicenses
    from github.Requester import Requester

class Enterprise(NonCompletableGithubObject):
    """
    This class represents Enterprises.

    The reference can be found here
    https://docs.github.com/en/enterprise-cloud@latest/rest/enterprise-admin

    The OpenAPI schema can be found at

    - /components/schemas/enterprise

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'slug': self._slug.value})

    @property
    def avatar_url(self) -> str:
        pass

    @property
    def created_at(self) -> datetime:
        pass

    @property
    def description(self) -> str:
        pass

    @property
    @deprecated('Use slug instead')
    def enterprise(self) -> str:
        pass

    @property
    def html_url(self) -> str:
        pass

    @property
    def id(self) -> int:
        pass

    @property
    def name(self) -> str:
        pass

    @property
    def node_id(self) -> str:
        pass

    @property
    def slug(self) -> str:
        pass

    @property
    def updated_at(self) -> datetime:
        pass

    @property
    def url(self) -> str:
        pass

    @property
    def website_url(self) -> str:
        pass

    @staticmethod
    def from_slug(requester: Requester, slug: str) -> Enterprise:
        pass

    def get_consumed_licenses(self, *, licence_users_per_page: int | None=None) -> EnterpriseConsumedLicenses:
        """
        :calls: `GET /enterprises/{enterprise}/consumed-licenses <https://docs.github.com/en/enterprise-cloud@latest/rest/enterprise-admin/license#list-enterprise-consumed-licenses>`_
        :param licence_users_per_page: int Number of users retrieved with the licences. Iterating over users property will fetch pages of this size. The default page size is 30, the maximum is 100.
        """
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass