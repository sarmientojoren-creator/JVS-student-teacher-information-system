from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import StudentForm
from .models import Student
from django.db.models import Q
from django.contrib import messages
from django.contrib.auth.decorators import login_required

PAGE_SIZE = 10

@login_required
def home(request):
    return render(request, "pages/home.html", {"active_page": "home"})

@login_required
def about(request):
    return render(request, "pages/about.html", {"active_page": "about"})

@login_required
def student_list(request):
    selected_course = request.GET.get("course", "").strip()
    search_query = request.GET.get("q", "").strip()

    students = Student.objects.order_by("last_name", "first_name")

    if selected_course:
        students = students.filter(course=selected_course)

    # Each search word can match a different name field.
    for term in search_query.split():
        students = students.filter(
            Q(first_name__icontains=term)
            | Q(middle_name__icontains=term)
            | Q(last_name__icontains=term)
            | Q(student_id__icontains=term)
            | Q(email__icontains=term)
        )

    courses = (
        Student.objects.exclude(course="")
        .order_by("course")
        .values_list("course", flat=True)
        .distinct()
    )

    page_obj = Paginator(students, PAGE_SIZE).get_page(
        request.GET.get("page")
    )

    return render(
        request,
        "students/student_list.html",
        {
            "students": page_obj.object_list,
            "page_obj": page_obj,
            "courses": courses,
            "selected_course": selected_course,
            "search_query": search_query,
            "active_page": "students",
        },
    )

@login_required
def student_create(request):
    form = StudentForm(
        request.POST if request.method == "POST" else None
    )

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Student added successfully.")
        return redirect("student_list")

    return render(
        request,
        "pages/record_form.html",
        {
            "form": form,
            "record_type": "Student",
            "cancel_url": "student_list",
            "active_page": "students",
        },
    )


@login_required
def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    form = StudentForm(
        request.POST if request.method == "POST" else None,
        instance=student,
    )

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Student updated successfully.")
        return redirect("student_list")

    return render(
        request,
        "pages/record_form.html",
        {
            "form": form,
            "record_type": "Student",
            "cancel_url": "student_list",
            "active_page": "students",
        },
    )

@login_required
@require_POST
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    student.delete()
    return redirect("student_list")