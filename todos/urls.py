from django.urls import path 
from . import views
urlpatterns=[
    path('hello/',views.hello_world_view,name='hello world'),
    path('',views.hello_python_view,name='hello python'),
    path('htmlrender',views.hello_html_view,name='hello_html'),
]