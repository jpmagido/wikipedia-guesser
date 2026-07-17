from django.urls import path
from . import views

urlpatterns = [
        path('', views.hello_world_view),
        path('hello', views.hello_world_view, name='hello_world'),
        path('special', views.special_view, name='special'),
        path('jp', views.hello_jp_view, name='hello_jp'),
        path('html', views.hello_html_view, name='hello_html'),
        path('query', views.hello_query_view, name='hello_query'),
        path('path/<int:num1>/<int:num2>', views.hello_path_view, name='hello_path'),
        path('new_user', views.new_user, name="new_user"),
        path('create_user', views.create_user, name="create_user"),
        path('banana', views.template_view, name="template"),
        path('todos', views.todos_view, name="todos"),
        path('delete_todo/<int:id>', views.delete_todo, name="delete_todo"),
        path('toggle_todo/<int:id>', views.toggle_todo, name="toggle_todo"),
        path('persons', views.persons_view, name="persons"),
        path('person/<int:id>', views.person_view, name="person"),
        ]
