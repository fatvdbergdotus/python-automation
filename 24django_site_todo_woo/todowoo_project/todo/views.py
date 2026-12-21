from django.db import IntegrityError
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm #added
from django.contrib.auth.models import User
from django.contrib.auth import login, logout, authenticate
from .forms import TodoForm
from .models import Todo
from django.utils import timezone
from django.shortcuts import get_object_or_404


# Create your views here.
def home(request):
    return render(request, 'todo/home.html')

def signupuser(request):
    if request.method == 'GET':
        return render(request, 'todo/signup.html', {'form': UserCreationForm()})
    elif request.POST['password1'] == request.POST['password2']:
        # add user
        try:
            user = User.objects.create_user(username=request.POST['username'], password=request.POST['password1'])  
            user.save()
            login(request, user)
            return redirect('todolist')
        except IntegrityError:
            return render(request, 'todo/signup.html', {'form': UserCreationForm(), 'error': 'That username has already been taken'})
    else:
        return render(request, 'todo/signup.html', {'form': UserCreationForm(), 'error': 'Passwords do not match'})

def loginuser(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('todolist')
        else:
            return render(request, 'todo/login.html', {'error': 'Invalid username or password'})
    return render(request, 'todo/login.html', {'form': AuthenticationForm()})

def logoutuser(request):
    if request.method == 'POST':
        logout(request)
        return redirect('home')
    return render(request, 'todo/logout.html')

def todolist(request):
    # todos = request.user.todo_set.all() # SIMILAR to filtering by user in the Todo model
    todos = Todo.objects.filter(user=request.user, date_completed__isnull=True)
    todos = todos.order_by('-important', 'title')
    todo_completed = Todo.objects.filter(user=request.user, date_completed__isnull=False)
    todo_completed = todo_completed.order_by('-important', 'title')
    return render(request, 'todo/todolist.html', {'todos': todos, 'todo_completed': todo_completed})

def createtodo(request):
    if request.method == 'POST':
        form = TodoForm(request.POST)
        if form.is_valid():
            todo = form.save(commit=False)
            todo.user = request.user
            todo.save()
            return redirect('todolist')
        else:
            return render(request, 'todo/createtodo.html', {'form': form, 'error': 'Invalid data submitted'})
    return render(request, 'todo/createtodo.html', {'form': TodoForm()})

def viewtodo(request, todo_id):
    todo = get_object_or_404(Todo, pk=todo_id, user=request.user)
    return render(request, 'todo/viewtodo.html', {'todo': todo})

def completetodo(request, todo_id):
    todo = get_object_or_404(Todo, pk=todo_id, user=request.user)
    if request.method == 'POST':
        todo.date_completed = timezone.now()
        todo.save()
    return redirect('todolist')

def notcompletetodo(request, todo_id):
    todo = get_object_or_404(Todo, pk=todo_id, user=request.user)
    if request.method == 'POST':
        todo.date_completed = None
        todo.save()
    return redirect('todolist')

def deletetodo(request, todo_id):
    todo = get_object_or_404(Todo, pk=todo_id, user=request.user)
    if request.method == 'POST':
        todo.delete()
    return redirect('todolist')

def edittodo(request, todo_id):
    todo = get_object_or_404(Todo, pk=todo_id, user=request.user)
    if request.method == 'POST':
        form = TodoForm(request.POST, instance=todo)
        if form.is_valid():
            form.save()
            return redirect('todolist')
        else:
            return render(request, 'todo/edittodo.html', {'form': form, 'error': 'Invalid data submitted'})
    return render(request, 'todo/edittodo.html', {'form': TodoForm(instance=todo)})
