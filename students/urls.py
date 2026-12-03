from django.urls import path

from . import views


urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("list/", views.student_list, name="student_list"),
    path(
        "students/add/", 
         views.student_create, 
         name="student_create"
    ),
    path(
        "students/<int:pk>/edit/",
        views.student_update,
        name="student_update",
    ),
    path(
        "students/<int:pk>/delete/",
        views.student_delete,
        name="student_delete",
    ),
]