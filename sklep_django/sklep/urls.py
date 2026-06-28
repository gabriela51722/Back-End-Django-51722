from django.urls import path
from . import views

urlpatterns = [
    path('', views.book_list, name='book_list'),
    path('edit/<int:book_id>/', views.book_list, name='book_edit'),
    path('delete/<int:book_id>/', views.book_delete, name='book_delete'),
]