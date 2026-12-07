from django.shortcuts import get_object_or_404, render, redirect
from .models import NoteModel
from .forms import NoteModelForm
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required


# Create your views here.
@login_required
def home(request):
    return render(request, "task/home.html")


@login_required
def notes(request):
    notes = NoteModel.objects.filter(user=request.user)
    return render(request, "task/note_list.html", {"notes": notes})


@login_required
def create_note(request):
    if request.method == "POST":
        task_form = NoteModelForm(request.POST)
        if task_form.is_valid():
            note = task_form.save(commit=False)
            note.user = request.user
            note.save()
            return redirect("notes")
    else:
        task_form = NoteModelForm()
    return render(request, "task/note_create.html", {"task_form": task_form})


@login_required
def update_note(request, note_id):
    note = get_object_or_404(NoteModel, id=note_id, user=request.user)
    if request.method == "POST":
        task_form = NoteModelForm(request.POST, instance=note)
        if task_form.is_valid():
            task_form.save()
            return redirect("notes")
    else:
        task_form = NoteModelForm(instance=note)
    return render(request, "task/update_list.html", {"task_form": task_form})


@login_required
def delete_note(request, note_id):
    note = get_object_or_404(NoteModel, id=note_id, user=request.user)
    if request.method == "POST":
        note.delete()
        return redirect("notes")

    return render(request, "task/note_confirm_delete.html", {"note": note})


def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:

        form = UserCreationForm()
    return render(request, "task/register.html", {"form": form})


def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("notes")
    else:
        form = AuthenticationForm()

    return render(request, "task/login.html", {"form": form})


@login_required
def logout_view(request):
    if request.method == "POST":
        logout(request)
        return redirect("login")
