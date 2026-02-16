from django.db import models
from django.conf import settings

User = settings.AUTH_USER_MODEL

class Resume(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE)
    file = models.FileField(upload_to="resumes/")
    skills = models.TextField()
    experience = models.TextField()
    education = models.TextField()
