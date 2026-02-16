from django.db import models
from jobs.models import Job
from accounts.models  import *

class Application(models.Model):

    STATUS = (
        ("pending","Pending"),
        ("shortlisted","Shortlisted"),
        ("rejected","Rejected"),
    )

    user = models.ForeignKey(CustomUser,on_delete=models.CASCADE)
    job = models.ForeignKey(Job,on_delete=models.CASCADE)
    status = models.CharField(max_length=20,choices=STATUS,default="pending")
    applied_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("user","job")
