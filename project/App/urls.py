from django.urls import path
from .views import *

 

urlpatterns = [
    path('', show_books, name="show_books"),
    path('add/',add_book, name="add_book"),
    path('edit/<int:id>/',edit_book, name="edit_book"),
    path('delete/<int:id>/',delete_book, name="delete_book"),
    path('dashboard/',dashboard, name="dashboard"),
]
