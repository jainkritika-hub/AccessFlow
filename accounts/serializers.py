from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Role

User = get_user_model()


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    roles = serializers.ListField(
        child=serializers.CharField(), write_only=True
    )

    class Meta:
        model = User
        fields = ["username", "email", "password", "roles"]

    def create(self, validated_data):
        roles_data = validated_data.pop("roles")
        user = User.objects.create_user(**validated_data)

        for role_name in roles_data:
            role, _ = Role.objects.get_or_create(name=role_name)
            user.roles.add(role)

        return user