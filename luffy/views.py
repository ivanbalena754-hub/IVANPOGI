from django.shortcuts import render
from .models import Project  # If using models

def home(request):
    projects = Project.objects.all()  # Fetch projects if using models
    return render(request, 'home.html', {'projects': projects})