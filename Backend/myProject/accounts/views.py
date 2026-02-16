from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import RegisterSerializer, LoginSerializer
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth import authenticate

# -----------------------------
# REGISTER VIEW
# -----------------------------
class RegisterView(APIView):
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()

        token = RefreshToken.for_user(user)

        return Response({
            "user": {
                "username": user.username,
                "role": user.role
            },
            "refresh": str(token),
            "access": str(token.access_token)
        }, status=status.HTTP_201_CREATED)


# -----------------------------
# LOGIN VIEW
# -----------------------------
class LoginView(APIView):
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data["user"]  # note the dict key

        token = RefreshToken.for_user(user)

        return Response({
            "user": {
                "username": user.username,
                "role": user.role
            },
            "refresh": str(token),
            "access": str(token.access_token)
        }, status=status.HTTP_200_OK)


# -----------------------------
# LOGOUT VIEW
# -----------------------------
class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            refresh_token = request.data.get("refresh")
            if not refresh_token:
                return Response({"error": "Refresh token is required"}, status=400)

            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response({"message": "Logout successful"}, status=200)
        except Exception as e:
            return Response({"error": str(e)}, status=400)


# -----------------------------
# CUSTOM TOKEN REFRESH VIEW
# -----------------------------
class CustomTokenRefreshView(APIView):
    def post(self, request):
        try:
            refresh_token = request.data.get("refresh")
            if not refresh_token:
                return Response({"error": "Refresh token is required"}, status=400)

            token = RefreshToken(refresh_token)
            return Response({
                "access": str(token.access_token),
                "refresh": str(token)
            }, status=200)
        except Exception as e:
            return Response({"error": str(e)}, status=400)
