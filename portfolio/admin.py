from django.contrib import admin
from .models import Project

class ProjectAdmin(admin.ModelAdmin):
    list_view = ("title", "description", "tech")


admin.site.register(Project, ProjectAdmin)
