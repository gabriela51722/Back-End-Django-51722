from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page
from django.core.cache import cache

from .models import Author, Genre, Book
from .serializers import AuthorSerializer, GenreSerializer, BookSerializer, BookListSerializer
from .permissions import IsOwnerOrReadOnly
from .filters import BookFilter
from .pagination import FlexiblePagination


class AuthorViewSet(viewsets.ModelViewSet):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name']
    ordering_fields = ['name', 'born']

    @action(detail=True, methods=['get'])
    def books(self, request, pk=None):
        author = self.get_object()
        qs = author.books.select_related('author').prefetch_related('genres')
        return Response(BookSerializer(qs, many=True, context={'request': request}).data)


class GenreViewSet(viewsets.ModelViewSet):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer


class BookViewSet(viewsets.ModelViewSet):
    permission_classes = [IsOwnerOrReadOnly]
    pagination_class = FlexiblePagination
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = BookFilter
    search_fields = ['title', 'isbn']
    ordering_fields = ['year', 'rating', 'created', 'title']
    ordering = ['-created']

    def get_queryset(self):
        return Book.objects.select_related('author', 'added_by').prefetch_related('genres')

    def get_serializer_class(self):
        if self.action == 'list':
            return BookListSerializer
        return BookSerializer

    def perform_create(self, serializer):
        serializer.save(added_by=self.request.user)
        cache.clear()

    @method_decorator(cache_page(60 * 10, key_prefix="book_list"))
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

    @action(detail=True, methods=['get'])
    def similar(self, request, pk=None):
        book = self.get_object()
        qs = Book.objects.filter(genres__in=book.genres.all()).exclude(pk=book.pk).distinct()[:5]
        return Response(BookListSerializer(qs, many=True).data)

    @action(detail=False, methods=['get'])
    def top_rated(self, request):
        qs = self.get_queryset().filter(rating__gte=8.0).order_by('-rating')[:10]
        return Response(BookListSerializer(qs, many=True).data)