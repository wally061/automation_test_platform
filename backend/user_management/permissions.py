from rest_framework import permissions
from django.contrib.auth.models import User
from .models import UserProfile


class IsAdminOrSelf(permissions.BasePermission):
    """
    允许管理员修改所有用户，普通用户只能修改自己
    """
    def has_object_permission(self, request, view, obj):
        # 管理员可以访问所有对象
        if request.user.is_staff:
            return True
        # 普通用户只能访问自己
        return obj == request.user


class IsAdminOrRoleOwner(permissions.BasePermission):
    """
    允许管理员管理所有角色，普通用户只能管理自己角色
    """
    def has_object_permission(self, request, view, obj):
        # 管理员可以访问所有对象
        if request.user.is_staff:
            return True
        # 普通用户只能访问自己角色
        if hasattr(request.user, 'profile') and request.user.profile.role:
            return obj == request.user.profile.role
        return False


class IsAdminOrHasPermission(permissions.BasePermission):
    """
    允许管理员访问，或拥有特定权限的用户访问
    """
    def has_permission(self, request, view):
        # 管理员可以访问所有视图
        if request.user.is_staff:
            return True
        # 检查用户是否有访问该视图的权限
        if hasattr(request.user, 'profile') and request.user.profile.role:
            # 获取当前视图的权限代码
            permission_codename = f"{view.basename}.{view.action}"
            return request.user.profile.role.permissions.filter(codename=permission_codename).exists()
        return False

    def has_object_permission(self, request, view, obj):
        # 管理员可以访问所有对象
        if request.user.is_staff:
            return True
        # 检查用户是否有访问该对象的权限
        if hasattr(request.user, 'profile') and request.user.profile.role:
            # 获取当前视图的权限代码
            permission_codename = f"{view.basename}.change_{view.basename[:-1]}"  # 例如：users.change_user
            return request.user.profile.role.permissions.filter(codename=permission_codename).exists()
        return False
