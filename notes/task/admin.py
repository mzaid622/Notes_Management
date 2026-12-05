from django.contrib import admin
from .models import CategoryModel, NoteModel


# Register your models here.
class CategoryModelAdmin(admin.ModelAdmin):
    list_display = ("name", "user", "created_at")
    search_fields = ("name", "user__username")
    list_filter = ("created_at",)


class NoteModelAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "user",
        "category",
        "is_pinned",
        "is_archived",
        "is_favorite",
        "created_at",
        "updated_at",
    )
    search_fields = ("title", "content", "user__username", "category__name")
    list_filter = (
        "is_pinned",
        "is_archived",
        "is_favorite",
        "created_at",
        "updated_at",
    )
    ordering = ("-created_at",)


admin.site.register(CategoryModel, CategoryModelAdmin)
admin.site.register(NoteModel, NoteModelAdmin)
