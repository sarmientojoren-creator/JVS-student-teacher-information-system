from django.contrib.auth import login
from django.shortcuts import redirect, render


def landing(request):
    if request.user.is_authenticated:
        return redirect("home")
    return redirect("login")