from __future__ import annotations
from datetime import datetime
from typing import Any
from github.GithubObject import Attribute, NonCompletableGithubObject, NotSet

class HookDeliverySummary(NonCompletableGithubObject):
    """
    This class represents a Summary of HookDeliveries.

    The OpenAPI schema can be found at

    - /components/schemas/hook-delivery-item

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'id': self._id.value})

    @property
    def action(self) -> str | None:
        pass

    @property
    def delivered_at(self) -> datetime | None:
        pass

    @property
    def duration(self) -> float | None:
        pass

    @property
    def event(self) -> str | None:
        pass

    @property
    def guid(self) -> str | None:
        pass

    @property
    def id(self) -> int | None:
        pass

    @property
    def installation_id(self) -> int | None:
        pass

    @property
    def redelivery(self) -> bool | None:
        pass

    @property
    def repository_id(self) -> int | None:
        pass

    @property
    def status(self) -> str | None:
        pass

    @property
    def status_code(self) -> int | None:
        pass

    @property
    def throttled_at(self) -> datetime:
        pass

    @property
    def url(self) -> str | None:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass

class HookDeliveryRequest(NonCompletableGithubObject):
    """
    This class represents a HookDeliveryRequest.

    The OpenAPI schema can be found at

    - /components/schemas/hook-delivery/properties/request

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'payload': self._payload.value})

    @property
    def headers(self) -> dict | None:
        pass

    @property
    def payload(self) -> dict | None:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass

class HookDeliveryResponse(NonCompletableGithubObject):
    """
    This class represents a HookDeliveryResponse.

    The OpenAPI schema can be found at

    - /components/schemas/hook-delivery/properties/response

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'payload': self._payload.value})

    @property
    def headers(self) -> dict | None:
        pass

    @property
    def payload(self) -> str | None:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass

class HookDelivery(HookDeliverySummary):
    """
    This class represents a HookDelivery.

    The OpenAPI schema can be found at

    - /components/schemas/hook-delivery

    """

    def _initAttributes(self) -> None:
        pass

    def __repr__(self) -> str:
        return self.get__repr__({'id': self._id.value})

    @property
    def request(self) -> HookDeliveryRequest | None:
        pass

    @property
    def response(self) -> HookDeliveryResponse | None:
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass