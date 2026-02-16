from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ("seeker", "Job Seeker"),
        ("recruiter", "Recruiter"),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, null=True, blank=True)
    is_verified = models.BooleanField(default=True)

    USERNAME_FIELD = "username"  # login with username
    REQUIRED_FIELDS = []  # nothing else required

    def __str__(self):
        return self.username
