from django.db import models
from django.conf import settings


class Template(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    preview_image = models.ImageField(upload_to='template_previews/', blank=True)

    def __str__(self):
        return self.name


class Portfolio(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=150)
    bio = models.TextField()
    template = models.ForeignKey(Template, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.user.username})"


class Project(models.Model):
    portfolio = models.ForeignKey(Portfolio, on_delete=models.CASCADE, related_name="projects")
    title = models.CharField(max_length=150)
    description = models.TextField()
    link = models.URLField(blank=True)

    def __str__(self):
        return self.title


class MediaUpload(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="uploads")
    file = models.ImageField(upload_to='project_uploads/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Upload for {self.project.title}"


class Skill(models.Model):
    portfolio = models.ForeignKey(Portfolio, on_delete=models.CASCADE, related_name="skills")
    name = models.CharField(max_length=100)
    level = models.CharField(max_length=50, blank=True)  # e.g. Beginner, Intermediate, Expert

    def __str__(self):
        return self.name


class Experience(models.Model):
    portfolio = models.ForeignKey(Portfolio, on_delete=models.CASCADE, related_name="experiences")
    organization = models.CharField(max_length=150)
    role = models.CharField(max_length=120)
    start_year = models.IntegerField()
    end_year = models.IntegerField(null=True, blank=True)  # null = present
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.role} at {self.organization}"