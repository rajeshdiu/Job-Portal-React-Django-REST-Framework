from django.urls import path
from .views import *

urlpatterns = [
    path("notifications/", NotificationListView.as_view()),
    path("read/<int:pk>/", MarkAsReadView.as_view()),
    path("read-all/", MarkAllReadView.as_view()),
]
