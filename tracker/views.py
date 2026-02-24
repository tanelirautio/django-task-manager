from django.shortcuts import render
from .models import Task

def home(request):
    tasks = Task.objects.order_by("status", "-priority", "due_date", "-created_at")
    return render(request, "tracker/home.html", {"tasks": tasks})
