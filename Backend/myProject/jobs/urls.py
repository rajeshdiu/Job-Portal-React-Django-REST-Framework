from django.urls import path
from .views import JobListCreateView, JobDetailView

urlpatterns = [
    path("JobListCreateView/", JobListCreateView.as_view()),        # /api/jobs/
    path("<int:pk>/", JobDetailView.as_view()),   # /api/jobs/2/
]
