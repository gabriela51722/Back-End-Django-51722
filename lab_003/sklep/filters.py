import django_filters
from .models import Book

class BookFilter(django_filters.FilterSet):
    year_min = django_filters.NumberFilter(field_name='year', lookup_expr='gte')
    year_max = django_filters.NumberFilter(field_name='year', lookup_expr='lte')
    rating_min = django_filters.NumberFilter(field_name='rating', lookup_expr='gte')
    genre = django_filters.CharFilter(field_name='genres__name', lookup_expr='iexact')

    class Meta:
        model = Book
        fields = ['available', 'author', 'year_min', 'year_max', 'rating_min', 'genre']