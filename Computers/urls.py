from django.urls import path
from . import views


urlpatterns = [
    path('show/', views.computer_list, name='computer_list'),
    path('show/<int:pk>/', views.computer_detail, name='computer_detail'),
    path('show/<int:pk>/vote/<str:up_or_down>/', views.vote, name='computer_vote'),
    path('add/', views.computer_create, name='computer_create'),
]