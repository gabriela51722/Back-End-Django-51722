from django.contrib import admin
from .models import Author, Genre, Book, Profil

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'born']
    search_fields = ['name']

@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'slug']
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'author', 'year', 'rating', 'available', 'added_by']
    list_filter = ['available', 'year', 'genres']
    search_fields = ['title', 'isbn']

@admin.register(Profil)
class ProfilAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'powiadomienia_email']
    search_fields = ['user__username']