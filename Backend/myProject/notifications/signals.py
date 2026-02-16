from django.db.models.signals import post_save
from django.dispatch import receiver
from applications.models import Application
from .models import Notification


@receiver(post_save, sender=Application)
def application_notification(sender, instance, created, **kwargs):

    if created:
        Notification.objects.create(
            user=instance.job.recruiter,
            title="New Job Application",
            message=f"{instance.user.email} applied for {instance.job.title}",
            type="job_apply"
        )
