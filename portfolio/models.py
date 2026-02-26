from django.db import models


class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    tech = models.CharField(max_length=100)  # e.g. "python", "javascript"
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
