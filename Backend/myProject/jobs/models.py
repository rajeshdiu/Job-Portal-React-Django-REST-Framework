from django.db import models
from django.conf import settings

User = settings.AUTH_USER_MODEL

class Job(models.Model):

    JOB_TYPE = (
        ("full","Full Time"),
        ("part","Part Time"),
        ("remote","Remote"),
    )

    recruiter = models.ForeignKey(User,on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    description = models.TextField()
    location = models.CharField(max_length=200)
    salary = models.IntegerField()
    job_type = models.CharField(max_length=20,choices=JOB_TYPE)
    deadline = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
