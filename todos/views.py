from django.shortcuts import render, redirect
from django.http import HttpResponse, HttpResponseNotAllowed
from .forms import UserForm, TodoForm, PersonForm
from .models import Todo, Person


def hello_world_view(request):
    return HttpResponse('Hello my friend')


def hello_jp_view(request):
    return HttpResponse('Hello JP, you are nice')


def hello_html_view(request):
    return render(request, 'todos/test.html')


def hello_path_view(request, num1, num2):
    return HttpResponse(f'hello {num1 + num2}!')


def hello_query_view(request):
    params = {
            'q': request.GET.get('q'),
            'name': request.GET.get('name'),
            }
    return render(request, 'todos/query.html', params)


def special_view(request):
    return redirect('hello_world')


def new_user(request):
    form = UserForm()
    return render(request, 'todos/new_user.html', {'form': form})


def create_user(request):
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            age = form.cleaned_data['age']
            job = form.cleaned_data['job']
            return HttpResponse(f'you posted : {name} {age} {job}')
        else:
            return HttpResponse('You fucked up !')
    else:
        return HttpResponseNotAllowed(['POST only'])


def template_view(request):
    context = {
            'name': 'JP',
            'age': 20,
            'skills': ['dev', 'marketing', 'tennis', 'cooking']
            }
    return render(request, 'todos/banana.html', context)


def todos_view(request):
    if request.method == 'GET':
        form = TodoForm()
        todos = Todo.objects.all
        return render(request, 'todos/todos.html', {'form': form, 'todos': todos})
    elif request.method == 'POST':
        form = TodoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('todos')
    else:
        return HttpResponseNotAllowed(['POST & GET only'])


def delete_todo(request, id):
    if request.method == 'DELETE':
        todo = Todo.objects.get(id=id)
        todo.delete()
        return HttpResponse('Todo deleted :)')
    else:
        return HttpResponse('Only DELETE requests')


def toggle_todo(request, id):
    todo = Todo.objects.get(id=id)
    todo.done = not todo.done
    todo.save()
    return HttpResponse(f'Todo {id} done status updated to {todo.done}')


def persons_view(request):
    if request.method == 'POST':
        form = PersonForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('persons')
        else:
            return HttpResponse('invalid form')
    elif request.method == 'GET':
        form = PersonForm()
        persons = Person.objects.all
        return render(request, 'todos/persons.html', {'form': form, 'persons': persons})
    else:
        return HttpResponseNotAllowed(['POST & GET request only'])


def person_view(request, id):
    person = Person.objects.get(id=id)
    return render(request, 'todos/person.html', {'person': person})
