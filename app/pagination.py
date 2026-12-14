from rest_framework.pagination import PageNumberPagination


class CustomPageNumberPagination(PageNumberPagination):
    """
    Custom pagination based on PageNumberPagination.

    Settings:
    - page_size: 10 records per page (default)
    - page_size_query_param: lets clients set the page size via a query param
    - max_page_size: at most 50 records per page
    """

    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 50
