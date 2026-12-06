from django.shortcuts import render
from django.http import HttpResponse
from .models import NoteModel, CategoryModel


# Create your views here.
def home(request):
    return render(request, "task/home.html")


def notes(request):
    notes = NoteModel.objects.all()
    return render(request, "task/note_list.html", {"notes": notes})
