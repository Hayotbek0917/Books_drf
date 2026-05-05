from rest_framework.viewsets import ModelViewSet
from rest_framework.filters import SearchFilter, OrderingFilter

from apps.models import Book
from apps.serializers import BookSerializer


class BookViewSet(ModelViewSet):
    queryset = Book.objects.annotate_with_availability()
    serializer_class = BookSerializer

    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['title', 'author__name']
    ordering_fields = ['rating', 'published_year']
    ordering = ['-rating', '-published_year']