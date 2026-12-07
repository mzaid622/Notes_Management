from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("notes/", views.notes, name="notes"),
    path("notes/create/", views.create_note, name="create_note"),
    path("notes/<int:note_id>/update/", views.update_note, name="update_note"),
    path("notes/<int:note_id>/delete/", views.delete_note, name="delete_note"),
    path("register/", views.register, name="register"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
]
