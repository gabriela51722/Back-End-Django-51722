from rest_framework import serializers
from .models import Author, Genre, Book

class AuthorSerializer(serializers.ModelSerializer):
    book_count = serializers.SerializerMethodField()

    class Meta:
        model = Author
        fields = ['id', 'name', 'bio', 'born', 'book_count']

    def get_book_count(self, obj):
        return obj.books.count()

class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ['id', 'name', 'slug']

class BookListSerializer(serializers.ModelSerializer):

    author_name = serializers.CharField(source='author.name', read_only=True)

    class Meta:
        model = Book
        fields = ['id', 'title', 'author_name', 'year', 'rating', 'available']

class BookSerializer(serializers.ModelSerializer):
    author = AuthorSerializer(read_only=True)
    genres = GenreSerializer(many=True, read_only=True)

    author_id = serializers.PrimaryKeyRelatedField(
        queryset=Author.objects.all(), source='author', write_only=True
    )
    genre_ids = serializers.PrimaryKeyRelatedField(
        queryset=Genre.objects.all(), source='genres', many=True, write_only=True, required=False
    )

    class Meta:
        model = Book
        fields = [
            'id', 'title', 'isbn', 'year', 'rating', 'available', 'created',
            'author', 'author_id', 'genres', 'genre_ids'
        ]
        read_only_fields = ['created']

    def validate_isbn(self, value):
        if not value.isdigit() or len(value) != 13:
            raise serializers.ValidationError("ISBN musi mieć dokładnie 13 cyfr.")
        return value
    def validate(self, data):
        if data.get('year', 0) > 2030:
            raise serializers.ValidationError({"year": "Rok wydania nie może być w odległej przyszłości."})
        return data