from __future__ import annotations
import email.utils
import re
import typing
from abc import ABC
from datetime import datetime, timezone
from decimal import Decimal
from operator import itemgetter
from typing import TYPE_CHECKING, Any, Callable, Union, overload
from typing_extensions import ParamSpec, Protocol, Self, TypeGuard, TypeVar
from . import Consts
from .GithubException import BadAttributeException, IncompletableObject
if TYPE_CHECKING:
    from .Requester import Requester
T = typing.TypeVar('T')
K = typing.TypeVar('K')
T_co = typing.TypeVar('T_co', covariant=True)
T_gh = typing.TypeVar('T_gh', bound='GithubObject')

class Attribute(Protocol[T_co]):

    @property
    def value(self) -> T_co:
        pass

def _datetime_from_http_date(value: str) -> datetime:
    """
    Convert an HTTP date to a datetime object.

    Raises ValueError for invalid dates.

    """
    pass

def _datetime_from_github_isoformat(value: str) -> datetime:
    """
    Convert an GitHub API timestamps to a datetime object.

    Raises ValueError for invalid timestamps.

    """
    pass

class _NotSetType(Attribute[Any]):

    def __repr__(self) -> str:
        return 'NotSet'

    @property
    def value(self) -> Any:
        pass

    @staticmethod
    def remove_unset_items(data: dict[str, Any]) -> dict[str, Any]:
        pass
NotSet = _NotSetType()
Opt = Union[T, _NotSetType]

def is_defined(v: T | _NotSetType) -> TypeGuard[T]:
    pass

def is_undefined(v: T | _NotSetType) -> TypeGuard[_NotSetType]:
    pass

def is_optional(v: Any, type: type | tuple[type, ...]) -> bool:
    pass

def is_optional_list(v: Any, type: type | tuple[type, ...]) -> bool:
    pass
camel_to_snake_case_regexp = re.compile('(?<!^)(?=[A-Z])')

@overload
def as_rest_api_attributes(graphql_attributes: dict[str, Any]) -> dict[str, Any]:
    pass

@overload
def as_rest_api_attributes(graphql_attributes: None) -> None:
    pass

def as_rest_api_attributes(graphql_attributes: dict[str, Any] | None) -> dict[str, Any] | None:
    """
    Converts attributes from GraphQL schema to REST API schema.

    The GraphQL API uses lower camel case (e.g. createdAt), whereas REST API uses snake case (created_at). Initializing
    REST API GithubObjects from GraphQL API attributes requires transformation provided by this method.

    Further renames GraphQL attributes to REST API attributes where the case conversion is not sufficient. For example,
    GraphQL attribute 'id' is equivalent to REST API attribute 'node_id'.

    """
    pass

def as_rest_api_attributes_list(graphql_attributes: list[dict[str, Any] | None]) -> list[dict[str, Any] | None]:
    pass

class _ValuedAttribute(Attribute[T]):

    def __init__(self, value: T):
        self._value = value

    @property
    def value(self) -> T:
        pass

class _BadAttribute(Attribute[T]):

    def __init__(self, value: Any, expectedType: Any, exception: Exception | None=None):
        self.__value = value
        self.__expectedType = expectedType
        self.__exception = exception

    @property
    def value(self) -> T:
        pass

class GithubObject(ABC):
    """
    Base class for all classes representing objects returned by the API.
    """
    '\n    A global debug flag to enable header validation by requester for all objects\n    '
    CHECK_AFTER_INIT_FLAG = False
    _url: Attribute[str]

    @classmethod
    def is_rest(cls) -> bool:
        pass

    @classmethod
    def is_graphql(cls) -> bool:
        pass

    @classmethod
    def setCheckAfterInitFlag(cls, flag: bool) -> None:
        pass

    def __init__(self, requester: Requester, headers: dict[str, str | int], attributes: Any):
        self._requester = requester
        self._initAttributes()
        self._storeAndUseAttributes(headers, attributes)
        if self.CHECK_AFTER_INIT_FLAG:
            requester.check_me(self)

    def _storeAndUseAttributes(self, headers: dict[str, str | int], attributes: Any) -> None:
        pass

    @property
    def requester(self) -> Requester:
        """
        Return my Requester object.

        For example, to make requests to API endpoints not yet supported by PyGitHub.

        """
        pass

    @property
    def raw_data(self) -> dict[str, Any]:
        """
        :type: dict
        """
        pass

    @property
    def raw_headers(self) -> dict[str, str | int]:
        """
        :type: dict
        """
        pass

    @staticmethod
    def _parentUrl(url: str) -> str:
        pass

    @staticmethod
    def __makeSimpleAttribute(value: Any, type: type[T]) -> Attribute[T]:
        pass

    @staticmethod
    def __makeSimpleListAttribute(value: list, type: type[T]) -> Attribute[T]:
        pass

    @staticmethod
    def __makeTransformedAttribute(value: T, type: type[T], transform: Callable[[T], K]) -> Attribute[K]:
        pass

    @staticmethod
    def _makeStringAttribute(value: int | str | None) -> Attribute[str]:
        pass

    @staticmethod
    def _makeIntAttribute(value: int | str | None) -> Attribute[int]:
        pass

    @staticmethod
    def _makeDecimalAttribute(value: Decimal | None) -> Attribute[Decimal]:
        pass

    @staticmethod
    def _makeFloatAttribute(value: float | None) -> Attribute[float]:
        pass

    @staticmethod
    def _makeBoolAttribute(value: bool | None) -> Attribute[bool]:
        pass

    @staticmethod
    def _makeDictAttribute(value: dict[str, Any]) -> Attribute[dict[str, Any]]:
        pass

    @staticmethod
    def _makeTimestampAttribute(value: int) -> Attribute[datetime]:
        pass

    @staticmethod
    def _makeDatetimeAttribute(value: str | None) -> Attribute[datetime]:
        pass

    @staticmethod
    def _makeHttpDatetimeAttribute(value: str | None) -> Attribute[datetime]:
        pass

    def _makeClassAttribute(self, klass: type[T_gh], value: Any) -> Attribute[T_gh]:
        pass

    def _makeUnionClassAttributeFromTypeName(self, type_name: str | None, fallback_type: str | None, value: Any, *class_and_names: tuple[type[T_gh], str]) -> Attribute[T_gh]:
        pass

    def _makeUnionClassAttributeFromTypeKey(self, type_key: str, default_type: str | None, value: Any, *class_and_names: tuple[type[T_gh], str]) -> Attribute[T_gh]:
        pass

    def _makeUnionClassAttributeFromTypeKeyAndValueKey(self, type_key: str, value_key: str, default_type: str | None, value: Any, *class_and_names: tuple[type[T_gh], str]) -> Attribute[T_gh]:
        pass

    @staticmethod
    def _makeListOfStringsAttribute(value: list[list[str]] | list[str] | list[str | int]) -> Attribute:
        pass

    @staticmethod
    def _makeListOfIntsAttribute(value: list[int]) -> Attribute:
        pass

    @staticmethod
    def _makeListOfDictsAttribute(value: list[dict[str, str | list[dict[str, str | list[int]]]]]) -> Attribute:
        pass

    @staticmethod
    def _makeListOfListOfStringsAttribute(value: list[list[str]]) -> Attribute:
        pass

    def _makeListOfClassesAttribute(self, klass: type[T_gh], value: Any) -> Attribute[list[T_gh]]:
        pass

    def _makeDictOfStringsToClassesAttribute(self, klass: type[T_gh], value: dict[str, int | dict[str, Any]]) -> Attribute[dict[str, T_gh]]:
        pass

    @property
    def etag(self) -> str | None:
        """
        :type: str
        """
        pass

    @property
    def last_modified(self) -> str | None:
        """
        :type: str
        """
        pass

    @property
    def last_modified_datetime(self) -> datetime | None:
        """
        :type: datetime
        """
        pass

    def get__repr__(self, params: dict[str, Any]) -> str:
        """
        Converts the object to a nicely printable string.
        """
        pass

    def _initAttributes(self) -> None:
        pass

    def _useAttributes(self, attributes: Any) -> None:
        pass

class GraphQlObject:

    @classmethod
    def is_graphql(cls) -> bool:
        pass

class NonCompletableGithubObject(GithubObject, ABC):

    def __init__(self, requester: Requester, headers: dict[str, str | int], attributes: dict[str, Any]):
        super().__init__(requester, headers, attributes)

class CompletableGithubObject(GithubObject, ABC):

    def __init__(self, requester: Requester, headers: dict[str, str | int] | None=None, attributes: dict[str, Any] | None=None, completed: bool | None=None, *, url: str | None=None, accept: str | None=None):
        """
        A CompletableGithubObject can be partially initialised (completed=False). Accessing attributes that are not
        initialized will then trigger a request to complete all attributes.

        A partially initialized CompletableGithubObject (completed=False) can be completed
        via ``complete()``. This requires the url to be given via parameter ``url`` or ``attributes``.

        With a requester where ``Requester.is_lazy == True``, this CompletableGithubObjects is
        partially initialized. This requires the url to be given via parameter ``url`` or ``attributes``.
        Any CompletableGithubObject created from this lazy object will be lazy itself if created with
        parameter ``url`` or ``attributes``.

        :param requester: requester
        :param headers: response headers
        :param attributes: attributes to initialize
        :param completed: do not update non-initialized attributes when True
        :param url: url of this instance, overrides attributes['url']
        :param accept: use this accept header when completing this instance

        """
        response_given = headers is not None
        if headers is None:
            headers = {}
        if attributes is None:
            attributes = {}
        if url is not None:
            attributes['url'] = url
        super().__init__(requester, headers, attributes)
        self.__completed = completed if isinstance(completed, bool) else False
        self.__completeHeaders = {'Accept': accept} if accept else None
        if requester.is_not_lazy and completed is None and (not response_given):
            self.complete()

    def _initAttributes(self) -> None:
        pass

    def __eq__(self, other: Any) -> bool:
        return other.__class__ is self.__class__ and other.requester.base_url == self.requester.base_url and (other._url.value.removeprefix(other.requester.base_url) == self._url.value.removeprefix(self.requester.base_url))

    def __hash__(self) -> int:
        return hash(self._url.value)

    def __ne__(self, other: Any) -> bool:
        return not self == other

    @property
    def completed(self) -> bool:
        pass

    @property
    def raw_data(self) -> dict[str, Any]:
        """
        :type: dict
        """
        pass

    @property
    def raw_headers(self) -> dict[str, str | int]:
        """
        :type: dict
        """
        pass

    @property
    def url(self) -> str:
        pass

    def complete(self) -> Self:
        pass

    def _completeIfNotSet(self, value: Attribute) -> None:
        pass

    def _completeIfNeeded(self) -> None:
        pass

    def _complete(self, parameters: dict[str, Any] | None=None) -> None:
        pass

    def _set_complete(self) -> None:
        pass

    def update(self, additional_headers: dict[str, Any] | None=None, parameters: dict[str, Any] | None=None) -> bool:
        """
        Check and update the object with conditional request :rtype: Boolean value indicating whether the object is
        changed.
        """
        pass

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        pass

class CompletableGithubObjectWithPaginatedProperty(CompletableGithubObject):
    """
    A CompletableGithubObject that has a property that is subject to pagination.

    An instance created from a Requester with a non-default value for ``per_page`` must have the
    ``per_page`` value in the URL in order for the paginated property to use the ``per_page`` value.

    """

    def __init__(self, requester: Requester, headers: dict[str, str | int] | None=None, attributes: dict[str, Any] | None=None, completed: bool | None=None, *, url: str | None=None, accept: str | None=None, per_page: int | None=None):
        assert per_page is None or (isinstance(per_page, int) and per_page > 0), per_page
        self.__pagination_parameters = {'page': 1}
        if per_page is not None:
            self.__pagination_parameters['per_page'] = per_page
        elif requester.per_page != Consts.DEFAULT_PER_PAGE:
            self.__pagination_parameters['per_page'] = requester.per_page
        else:
            pass
        super().__init__(requester, headers, attributes, completed, url=url, accept=accept)

    @property
    def _pagination_parameters(self) -> dict[str, Any]:
        pass

    def _pagination_parameters_with(self, page: int, per_page: int | None) -> dict[str, Any]:
        pass

    def _complete(self, parameters: dict[str, Any] | None=None) -> None:
        pass

    def update(self, additional_headers: dict[str, Any] | None=None, parameters: dict[str, Any] | None=None) -> bool:
        pass
Param = ParamSpec('Param')
RetType = TypeVar('RetType')

def method_returns(*, schema_property: str | None=None) -> Callable[[Callable[Param, RetType]], Callable[Param, RetType]]:
    pass