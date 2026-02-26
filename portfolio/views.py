from django.shortcuts import render
from .models import Project

def home(request):
    projects = Project.objects.all()[:3] ##This shows 3 n the hompage#
    context = {
        "name": "Jesse",
        "tagline": "I build things for the web",
        "projects": projects,


    } 
    return render(request, "home.html", context)



def projects(request):
    all_projects = Project.objects.all()
    context = {
        "projects": all_projects
    }
    return render(request, "projects.html", context)


def about(request):
    context = {
        "bio":"I am developer passionate about clean code and great design. ",
        "skills": ["python", "Django", "JavaScript", "PostgreSQL"], 
    }

    return render(request, "about.html", context)

def contact(request):
    context = {
        "number" : "O539603803"
    }
    return render(request, "contact.html", context)