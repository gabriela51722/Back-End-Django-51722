from django import forms
from .models import Book

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'published_year', 'genre', 'is_available']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Wpisz tytuł książki'}),
            'author': forms.TextInput(attrs={'placeholder': 'Imię i nazwisko autora'}),
            'published_year': forms.NumberInput(attrs={'placeholder': 'Np. 2026'}),
            'genre': forms.TextInput(attrs={'placeholder': 'Np. Fantastyka'}),
        }