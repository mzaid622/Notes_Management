from django.forms import ModelForm
from .models import NoteModel


class NoteModelForm(ModelForm):
    class Meta:
        model = NoteModel
        exclude = ["user", "created_at", "updated_at"]
