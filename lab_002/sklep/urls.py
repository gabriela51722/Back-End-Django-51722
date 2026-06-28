from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView
from . import views
from .auth import BiblioTokenView

router = DefaultRouter()
router.register('authors', views.AuthorViewSet, basename='author')
router.register('genres', views.GenreViewSet, basename='genre')
router.register('books', views.BookViewSet, basename='book')

urlpatterns = [
#drf routery
    path('api/', include(router.urls)),

  #jwt
    path('auth/token/', BiblioTokenView.as_view(), name='token_obtain'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]