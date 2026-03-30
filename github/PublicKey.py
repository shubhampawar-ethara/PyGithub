from __future__ import annotations
from base64 import b64encode
from typing import Any
from nacl import encoding, public
from github.GithubObject import Attribute, CompletableGithubObject, NotSet

def encrypt(public_key: str, secret_value: str) -> str:
    """
    Encrypt a Unicode string using the public key.
    """
    pass

class PublicKey(CompletableGithubObject):
    """
    This class represents either an organization public key or a repository public key.

    The reference can be found here
    https://docs.github.com/en/rest/reference/actions#get-an-organization-public-key
    or    here
    https://docs.github.com/en/rest/reference/actions#get-a-repository-public-key

    The OpenAPI schema can be found at

    - /components/schemas/actions-public-key

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'key_id': self._key_id.value, 'key': self._key.value})

    @property
    def created_at(self) -> str:
        pass

    @property
    def id(self) -> int:
        pass

    @property
    def key(self) -> str:
        pass

    @property
    def key_id(self) -> str | int:
        pass

    @property
    def title(self) -> str:
        pass

    @property
    def url(self) -> str:
        pass

    def encrypt(self, unencrypted_value: str) -> str:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass