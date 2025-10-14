from django.contrib.auth import authenticate
from rest_framework import serializers, status

from apps.accounts.models import CustomUser


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ['id', 'username', 'role', 'first_name', 'last_name']


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(max_length=66, write_only=True)

    class Meta:
        model = CustomUser
        fields = ['id', 'username', 'password', 'role', 'created_at']

    def create(self, validated_data):
        try:
            user = CustomUser.objects.create_user(**validated_data)
        except Exception as e:
            raise serializers.ValidationError({"error": str(e)})
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=66)
    password = serializers.CharField(max_length=30)

    def validate(self, attrs):
        username = attrs.get('username')
        password = attrs.get('password')
        if not username or not password:
            raise serializers.ValidationError({"error": "Malumot kiritish shart"}, code=status.HTTP_400_BAD_REQUEST)

        user = authenticate(username=username, password=password)
        if not user:
            raise serializers.ValidationError({"error": "Foydalanuvchi topilmadi"}, code=status.HTTP_404_NOT_FOUND)
        attrs['user'] = user

        return attrs
