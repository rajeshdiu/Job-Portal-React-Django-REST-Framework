from .models import Notification

def send_notification(user, title, message, type="system"):
    Notification.objects.create(
        user=user,
        title=title,
        message=message,
        type=type
    )
