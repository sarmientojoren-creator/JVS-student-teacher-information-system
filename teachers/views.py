from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import TeacherForm
from .models import Teacher
from django.db.models import Q
from django.contrib import messages
from django.contrib.auth.decorators import login_required

PAGE_SIZE = 10


@login_required
def teacher_list(request):
    selected_subject = request.GET.get("subject", "").strip()
    search_query = request.GET.get("q", "").strip()

    teachers = Teacher.objects.order_by("last_name", "first_name")

    if selected_subject:
        teachers = teachers.filter(subject=selected_subject)

    for term in search_query.split():
        teachers = teachers.filter(
            Q(first_name__icontains=term)
            | Q(middle_name__icontains=term)
            | Q(last_name__icontains=term)
            | Q(email__icontains=term)
            | Q(subject__icontains=term)
            | Q(phone__icontains=term)
        )

    subjects = (
        Teacher.objects.exclude(subject="")
        .order_by("subject")
        .values_list("subject", flat=True)
        .distinct()
    )

    page_obj = Paginator(teachers, PAGE_SIZE).get_page(
        request.GET.get("page")
    )

    return render(
        request,
        "teachers/teacher_list.html",
        {
            "teachers": page_obj.object_list,
            "page_obj": page_obj,
            "subjects": subjects,
            "selected_subject": selected_subject,
            "search_query": search_query,
            "active_page": "teachers",
        },
    )


@login_required
def teacher_create(request):
    form = TeacherForm(
        request.POST if request.method == "POST" else None
    )

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Teacher added successfully.")
        return redirect("teacher_list")

    return render(
        request,
        "pages/record_form.html",
        {
            "form": form,
            "record_type": "Teacher",
            "cancel_url": "teacher_list",
            "active_page": "teachers",
        },
    )


@login_required
def teacher_update(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    form = TeacherForm(
        request.POST if request.method == "POST" else None,
        instance=teacher,
    )

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Teacher updated successfully.")
        return redirect("teacher_list")

    return render(
        request,
        "pages/record_form.html",
        {
            "form": form,
            "record_type": "Teacher",
            "cancel_url": "teacher_list",
            "active_page": "teachers",
        },
    )


@require_POST
def teacher_delete(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    teacher.delete()
    return redirect("teacher_list")