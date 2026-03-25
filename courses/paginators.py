from rest_framework.pagination import PageNumberPagination, LimitOffsetPagination
class MyPaginator(LimitOffsetPagination):
    pass
   # page_size = 3
   # page_query_param = 'p'