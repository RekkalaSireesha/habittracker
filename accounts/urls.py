from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add/', views.add_habit, name='add_habit'),
    path('edit/<int:id>/', views.edit_habit, name='edit_habit'),
    path('delete/<int:id>/', views.delete_habit, name='delete_habit'),
    path('register/', views.register, name='register'),
]