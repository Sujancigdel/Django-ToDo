from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import ToDo
from .forms import ToDoForms  

@login_required
def todo_list(request):
    todos = ToDo.objects.order_by('-CreatedAt')
    return render(request, 'todo/todo_list.html', {'todos': todos})

@login_required
def todo_create(request):
    if request.method == 'POST':
        form = ToDoForms(request.POST)
        if form.is_valid():
            form.save()
            return redirect('todo list')
    else:
        form = ToDoForms()
    return render(request, 'todo/todo_form.html', {'form': form})

@login_required
def todo_edit(request, pk):
    todo = get_object_or_404(ToDo, pk=pk)
    if request.method == 'POST':
        form = ToDoForms(request.POST, instance=todo)
        if form.is_valid():
            form.save()
            return redirect('todo list')
    else:
        form = ToDoForms(instance=todo)
    return render(request, 'todo/todo_form.html', {'form': form, 'todo': todo})

@login_required
def todo_delete(request, pk):
    todo = get_object_or_404(ToDo, pk=pk)
    if request.method == 'POST':
        todo.delete()
        return redirect('todo list')
    return render(request, 'todo/todo_confirmDelete.html', {'todo': todo})

@login_required
def todo_replace(request, pk):
    todo = get_object_or_404(ToDo, pk=pk)
    todo.status = not todo.status
    todo.save()
    return redirect('todo list')