from django.urls import path
from . import views

urlpatterns = [
    path('',views.todo_list ,name='todo list'),
    path('create/',views.todo_create,name='create'),
    path('edit/<int:pk>',views.todo_edit,name='edit'),
    path('delete/<int:pk>',views.todo_delete,name='delete'),
    path('replace/<int:pk>',views.todo_replace,name='replace')
]
