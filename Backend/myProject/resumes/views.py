from rest_framework import generics
from resumes.serializers import ResumeSerializer
from resumes.models import Resume
from rest_framework.permissions import IsAuthenticated


class ResumeView(generics.RetrieveUpdateAPIView):
    serializer_class = ResumeSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return Resume.objects.get_or_create(user=self.request.user)[0]

    def perform_update(self,serializer):
        serializer.save(user=self.request.user)
