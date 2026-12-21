from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import TaskForm
from .models import Task


def home(request):
    """List tasks: pending first, ordered by deadline (see Task.Meta)."""
    tasks = Task.objects.all()
    return render(request, "home.html", {"tasks": tasks})


def add_task(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = TaskForm()
    return render(request, "add_task.html", {"form": form})


def edit_task(request, id):
    task = get_object_or_404(Task, id=id)
    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = TaskForm(instance=task)
    return render(request, "edit_task.html", {"form": form, "task": task})


@require_POST
def complete_task(request, id):
    task = get_object_or_404(Task, id=id)
    task.completed = True
    task.save(update_fields=["completed"])
    return redirect("home")


@require_POST
def delete_task(request, id):
    task = get_object_or_404(Task, id=id)
    task.delete()
    return redirect("home")
