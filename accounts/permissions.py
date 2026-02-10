from rest_framework.permissions import BasePermission


class HasRolePermission(BasePermission):
    required_role = None

    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False

        return request.user.roles.filter(name=self.required_role).exists()
