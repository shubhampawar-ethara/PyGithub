from __future__ import annotations
from collections.abc import Callable, Iterator
from typing import Any, Generic, TypeVar, overload
from urllib.parse import parse_qs
from github import Consts
from github.GithubObject import GithubObject
from github.Requester import Requester
T = TypeVar('T', bound=GithubObject)

class PaginatedListBase(Generic[T]):
    __elements: list[T]

    def _couldGrow(self) -> bool:
        pass

    def _fetchNextPage(self) -> list[T]:
        pass

    def __init__(self, elements: list[T] | None=None) -> None:
        self.__elements = [] if elements is None else elements

    @overload
    def __getitem__(self, index: int) -> T:
        ...

    @overload
    def __getitem__(self, index: slice) -> _Slice:
        ...

    def __getitem__(self, index: int | slice) -> T | _Slice:
        assert isinstance(index, (int, slice))
        if isinstance(index, int):
            self.__fetchToIndex(index)
            return self.__elements[index]
        else:
            return self._Slice(self, index)

    def __iter__(self) -> Iterator[T]:
        yield from self.__elements
        while self._couldGrow():
            newElements = self._grow()
            yield from newElements

    def _isBiggerThan(self, index: int) -> bool:
        pass

    def __fetchToIndex(self, index: int) -> None:
        pass

    def _grow(self) -> list[T]:
        pass

    def _clear(self) -> None:
        pass

    def _reverse(self) -> None:
        pass

    class _Slice:

        def __init__(self, theList: PaginatedListBase[T], theSlice: slice):
            self.__list = theList
            self.__start = theSlice.start or 0
            self.__stop = theSlice.stop
            self.__step = theSlice.step or 1

        def __iter__(self) -> Iterator[T]:
            index = self.__start
            while not self.__finished(index):
                if self.__list._isBiggerThan(index):
                    yield self.__list[index]
                    index += self.__step
                else:
                    return

        def __finished(self, index: int) -> bool:
            pass

class PaginatedList(PaginatedListBase[T]):
    """
    This class abstracts the `pagination of the REST API <https://docs.github.com/en/rest/guides/traversing-with-pagination>`_
    and the `GraphQl API <https://docs.github.com/en/graphql/guides/using-pagination-in-the-graphql-api>`_.

    You can simply enumerate through instances of this class::

        for repo in user.get_repos():
            print(repo.name)

    If you want to know the total number of items in the list::

        print(user.get_repos().totalCount)

    You can also index them or take slices::

        second_repo = user.get_repos()[1]
        first_repos = user.get_repos()[:10]

    If you want to iterate in reversed order, just do::

        for repo in reversed(user.get_repos()):
            print(repo.name)

    And if you really need it, you can explicitly access a specific page::

        repos = user.get_repos()
        assert repos.is_rest, "get_page not supported by the GraphQL API"

        some_repos = repos.get_page(0)
        some_other_repos = repos.get_page(3)

    Individual items of this list are fetched in pages. The size of those pages
    is configured via ``per_page`` when creating the :class:`github.MainClass.Github` instance::

        g = github.Github(per_page=100)

    The default page size is 30. The maximum page size is usually 100.

    Paginated lists are returned by ``get_…`` methods. Additionally, some classes have one property
    that is a paginated list, called `paginated property <https://pygithub.readthedocs.io/en/stable/utilities.html#classes-with-paginated-properties>`_.

    """

    def __init__(self, contentClass: type[T], requester: Requester, firstUrl: str | None=None, firstParams: dict[str, Any] | None=None, *, headers: dict[str, str] | None=None, list_item: str | list[str]='items', total_count_item: str='total_count', firstData: Any | None=None, firstHeaders: dict[str, str | int] | None=None, attributesTransformer: Callable[[dict[str, Any]], dict[str, Any]] | None=None, graphql_query: str | None=None, graphql_variables: dict[str, Any] | None=None):
        if firstUrl is None and firstData is None and (graphql_query is None):
            raise ValueError('Either firstUrl or graphql_query must be given')
        if firstUrl is not None and graphql_query is not None:
            raise ValueError('Only one of firstUrl or graphql_query can be given')
        if graphql_query is not None:
            if not (isinstance(list_item, list) and all((isinstance(item, str) for item in list_item))):
                raise ValueError('With graphql_query given, item_list must be a list of strings')
        firstParams = firstParams or {}
        if 'per_page' not in firstParams and requester.per_page != Consts.DEFAULT_PER_PAGE:
            firstParams['per_page'] = requester.per_page
        self.__requester = requester
        self.__contentClass = contentClass
        self.__is_rest = firstUrl is not None or firstData is not None
        self.__firstUrl = firstUrl
        self.__firstParams: dict[str, Any] = firstParams
        self.__firstData = firstData
        self.__firstHeaders = firstHeaders
        self.__nextUrl = firstUrl
        self.__nextParams: dict[str, Any] = firstParams
        self.__lastUrl: str | None = None
        self.__headers = headers
        self.__list_item = list_item
        self.__total_count_item = total_count_item
        self._reversed = False
        self.__totalCount: int | None = None
        self._attributesTransformer = attributesTransformer
        self.__graphql_query = graphql_query
        self.__graphql_variables = graphql_variables or {}
        self.__page_info = None
        first_page = []
        if firstData is not None:
            first_page = self._getPage(firstData, firstHeaders)
            if self.__nextUrl is None and self.__totalCount is None:
                self.__totalCount = len(first_page)
        super().__init__(first_page)

    @property
    def is_rest(self) -> bool:
        pass

    @property
    def is_graphql(self) -> bool:
        pass

    def _transformAttributes(self, element: dict[str, Any]) -> dict[str, Any]:
        pass

    @property
    def totalCount(self) -> int:
        pass

    def _getLastPageUrl(self) -> str | None:
        pass

    @property
    def reversed(self) -> PaginatedList[T]:
        pass

    def __reverse(self) -> None:
        pass

    def __reversed__(self) -> PaginatedList[T]:
        return self.reversed

    def _couldGrow(self) -> bool:
        pass

    def _get_graphql_pagination(self, data: dict[str, Any], path: list[str]) -> dict[str, Any]:
        pass

    def _fetchNextPage(self) -> list[T]:
        pass

    def _getPage(self, data: Any, headers: dict[str, str | int] | None) -> list[T]:
        pass

    def __parseLinkHeader(self, headers: dict[str, str | int]) -> dict[str, str]:
        pass

    def get_page(self, page: int) -> list[T]:
        pass

    @classmethod
    def override_attributes(cls, overrides: dict[str, Any]) -> Callable[[dict[str, Any]], dict[str, Any]]:
        pass

    @classmethod
    def merge_dicts(cls, d1: dict[str, Any], d2: dict[str, Any]) -> dict[str, Any]:
        pass

    @classmethod
    def paths_of_dict(cls, d: dict) -> dict:
        pass