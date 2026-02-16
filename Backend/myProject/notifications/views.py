from rest_framework import generics
from .models import Notification
from .serializers import NotificationSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

# List notifications
class NotificationListView(generics.ListAPIView):
    serializer_class = NotificationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Notification.objects.filter(user=self.request.user)


# Mark single notification as read
class MarkAsReadView(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self,request,pk):
        notif = Notification.objects.get(pk=pk, user=request.user)
        notif.is_read = True
        notif.save()
        return Response({"message":"Marked as read"})


# Mark all as read
class MarkAllReadView(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self,request):
        Notification.objects.filter(user=request.user, is_read=False).update(is_read=True)
        return Response({"message":"All notifications read"})
