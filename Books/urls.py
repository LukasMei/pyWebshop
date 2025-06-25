from django.urls import path
from . import views


urlpatterns = [
    path('show/', views.BookListView.as_view(), name='book_list'),
    path('show/<int:pk>/', views.BookDetailView.as_view(), name='book_detail'),
    path('add/', views.BookCreateView.as_view(), name='book_create'),
]
