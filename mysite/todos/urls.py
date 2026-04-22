from django.urls import path
from . import views

urlpatterns = [
    path('hello/', views.hello_world_view, name='hello_world'),
    path('', views.hello_python_view, name='hello_python'),
    path('htmlrender/', views.hello_html_view, name='hello_html'),
    path('helloname/<str:name>', views.hello_path, name='hello_path'),
    path('helloquery/', views.hello_query, name='hello_query'),
    # Todo URLs
    path('todos/', views.todo_list, name='todo_list'),
    path('todos/create/', views.todo_create, name='todo_create'),
    path('todos/<int:pk>/update/', views.todo_update, name='todo_update'),
    path('todos/<int:pk>/delete/', views.todo_delete, name='todo_delete'),
    path('todos/<int:pk>/toggle/', views.todo_toggle, name='todo_toggle'),
]