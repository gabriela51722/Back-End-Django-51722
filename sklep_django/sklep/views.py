from django.shortcuts import render, get_object_or_404, redirect
from .models import Book
from .forms import BookForm

def book_list(request, book_id=None):

    search_query = request.GET.get('search', '')
    if search_query:
        books = Book.objects.filter(title__icontains=search_query) | Book.objects.filter(author__icontains=search_query)
    else:
        books = Book.objects.all()

    if book_id:
        book_instance = get_object_or_404(Book, id=book_id)
        form = BookForm(request.POST or None, instance=book_instance)
    else:
        book_instance = None
        form = BookForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('book_list')

    return render(request, 'sklep/book_list.html', {
        'books': books,
        'form': form,
        'editing_book': book_instance,
        'search_query': search_query
    })

def book_delete(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    if request.method == 'POST':
        book.delete()
        return redirect('book_list')
    return render(request, 'sklep/book_confirm_delete.html', {'book': book})