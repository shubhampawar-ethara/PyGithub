from __future__ import annotations
from typing_extensions import deprecated
from github.Auth import AppAuth, AppInstallationAuth

@deprecated('Use github.Auth.AppInstallationAuth instead')
class AppAuthentication(AppInstallationAuth):

    def __init__(self, app_id: int | str, private_key: str, installation_id: int, token_permissions: dict[str, str] | None=None):
        super().__init__(app_auth=AppAuth(app_id, private_key), installation_id=installation_id, token_permissions=token_permissions)