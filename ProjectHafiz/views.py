from django.shortcuts import redirect, render
from django.http import Http404
from django.contrib import messages

# Import model dan form
from .models import Task
from .forms import TaskForm

# 1. View untuk halaman daftar task
def index_view(request):
    tasks = Task.objects.all()
    context = {
        'tasks': tasks
    }
    return render(request, 'ProjectHafiz/index.html', context)

# 2. View untuk halaman detail task
def detail_view(request, task_id):
    try:
        task = Task.objects.get(pk=task_id)
        context = {
            'task': task
        }
    except Task.DoesNotExist:
        raise Http404("Task tidak ditemukan.")
    return render(request, 'ProjectHafiz/detail.html', context)

# 3. View untuk halaman form TAMBAH task
def create_view(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Sukses Menambah Task baru.')
            return redirect('ProjectHafiz:index')
    else:
        form = TaskForm()
    return render(request, 'ProjectHafiz/form.html', {'form': form})

# 4. View untuk halaman form UBAH task
def update_view(request, task_id):
    try:
        task = Task.objects.get(pk=task_id)
    except Task.DoesNotExist:
        raise Http404("Task tidak ditemukan.")

    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            messages.success(request, 'Sukses Mengubah Task.')
            return redirect('ProjectHafiz:index')
    else:
        form = TaskForm(instance=task)
    return render(request, 'ProjectHafiz/form.html', {'form': form})

# 5. View untuk MENGHAPUS data task
def delete_view(request, task_id):
    try:
        # Mengambil data task yang akan dihapus berdasarkan task id
        task = Task.objects.get(pk=task_id)
        # Menghapus data dari table tasks
        task.delete()
        # Mengeset pesan sukses dan redirect ke halaman daftar task
        messages.success(request, 'Sukses Menghapus Task.')
        # Diubah ke ProjectHafiz:index agar sesuai namespace kamu
        return redirect('ProjectHafiz:index')
    except Task.DoesNotExist:
        # Jika data task tidak ditemukan, redirect ke 404
        raise Http404("Task tidak ditemukan.")