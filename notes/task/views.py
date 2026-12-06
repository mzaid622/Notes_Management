from django.shortcuts import render, redirect
from .models import NoteModel
from .forms import NoteModelForm


# Create your views here.
def home(request):
    return render(request, "task/home.html")


def notes(request):
    notes = NoteModel.objects.all()
    return render(request, "task/note_list.html", {"notes": notes})


def create_note(request):
    if request.method == "POST":
        task_form = NoteModelForm(request.POST)
        if task_form.is_valid():
            task_form.save(commit=False)
            task_form.instance.user = request.user
            task_form.save()
            return redirect("notes")
    else:
        task_form = NoteModelForm()
        return render(request, "task/note_create.html", {"task_form": task_form})
