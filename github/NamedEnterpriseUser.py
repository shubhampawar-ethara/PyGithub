from __future__ import annotations
from typing import Any
from github.GithubObject import Attribute, CompletableGithubObject, NotSet

class NamedEnterpriseUser(CompletableGithubObject):
    """
    This class represents NamedEnterpriseUsers.

    The reference can be found here
    https://docs.github.com/en/enterprise-cloud@latest/rest/enterprise-admin/license#list-enterprise-consumed-licenses

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'login': self._github_com_login.value})

    @property
    def enterprise_server_primary_emails(self) -> list:
        pass

    @property
    def enterprise_server_user(self) -> bool:
        pass

    @property
    def enterprise_server_user_ids(self) -> list:
        pass

    @property
    def github_com_enterprise_roles(self) -> list:
        pass

    @property
    def github_com_login(self) -> str:
        pass

    @property
    def github_com_member_roles(self) -> list:
        pass

    @property
    def github_com_name(self) -> str:
        pass

    @property
    def github_com_orgs_with_pending_invites(self) -> list:
        pass

    @property
    def github_com_profile(self) -> str:
        pass

    @property
    def github_com_saml_name_id(self) -> str:
        pass

    @property
    def github_com_two_factor_auth(self) -> bool:
        pass

    @property
    def github_com_user(self) -> bool:
        pass

    @property
    def github_com_verified_domain_emails(self) -> list:
        pass

    @property
    def license_type(self) -> str:
        pass

    @property
    def total_user_accounts(self) -> int:
        pass

    @property
    def visual_studio_license_status(self) -> str:
        pass

    @property
    def visual_studio_subscription_email(self) -> str:
        pass

    @property
    def visual_studio_subscription_user(self) -> bool:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass