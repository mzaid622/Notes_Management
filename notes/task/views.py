from django.shortcuts import get_object_or_404, render, redirect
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


def delete_note(request, note_id):
    note = get_object_or_404(NoteModel, id=note_id, user=request.user)
    if request.method == "POST":
        note.delete()
        return redirect("notes")

    return render(request, "task/note_confirm_delete.html", {"note": note})
