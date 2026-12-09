from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, redirect, render

from .forms import TaskForm
from .models import Task


def task_list(request):
    query = request.GET.get("q", "").strip()
    tasks = Task.objects.all()
    if query:
        tasks = tasks.filter(title__icontains=query)

    paginator = Paginator(tasks, 5)
    page_obj = paginator.get_page(request.GET.get("page"))

    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("task_list")
    else:
        form = TaskForm()

    return render(
        request,
        "todos/task_list.html",
        {"page_obj": page_obj, "form": form, "query": query},
    )


def task_edit(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect("task_list")
    else:
        form = TaskForm(instance=task)
    return render(request, "todos/task_form.html", {"form": form, "task": task})


def task_complete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        task.completed = not task.completed
        task.save()
    return redirect("task_list")


def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        task.delete()
    return redirect("task_list")
