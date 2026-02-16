from rest_framework import serializers
from .models import CustomUser
from django.contrib.auth import authenticate
from django.core.validators import MinLengthValidator

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, validators=[MinLengthValidator(8)])
    confirm_password = serializers.CharField(write_only=True)

    class Meta:
        model = CustomUser
        fields = ["username", "password", "confirm_password", "role"]

    def validate(self, data):
        if data['password'] != data['confirm_password']:
            raise serializers.ValidationError("Passwords do not match")
        return data

    def create(self, validated_data):
        validated_data.pop('confirm_password')
        user = CustomUser(username=validated_data['username'], role=validated_data.get('role'))
        user.set_password(validated_data['password'])  
        user.save()
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()

    def validate(self, data):
        print("Authenticating:", data)
        user = authenticate(username=data["username"], password=data["password"])
        print("Auth result:", user)
        if not user:
            raise serializers.ValidationError("Invalid credentials")
        return {"user": user}

