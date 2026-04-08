from rest_framework import serializers
from django.contrib.auth.models import User, Permission
from .models import Role, UserProfile


# 权限序列化器
class PermissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Permission
        fields = ['id', 'name', 'codename', 'content_type__app_label', 'content_type__model']
        read_only_fields = ['id']


# 角色序列化器
class RoleSerializer(serializers.ModelSerializer):
    permissions = PermissionSerializer(many=True, read_only=True)
    permission_ids = serializers.PrimaryKeyRelatedField(
        many=True, write_only=True, queryset=Permission.objects.all(), source='permissions'
    )

    class Meta:
        model = Role
        fields = ['id', 'name', 'description', 'permissions', 'permission_ids', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


# 用户信息序列化器
class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id', 'phone', 'avatar', 'department', 'position', 'role']


# 用户序列化器
class UserSerializer(serializers.ModelSerializer):
    profile = UserProfileSerializer()
    role = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'is_active', 'is_staff', 'is_superuser', 
                  'date_joined', 'last_login', 'profile', 'role']
        read_only_fields = ['id', 'date_joined', 'last_login']

    def get_role(self, obj):
        if hasattr(obj, 'profile') and obj.profile.role:
            return {
                'id': obj.profile.role.id,
                'name': obj.profile.role.name
            }
        return None

    def update(self, instance, validated_data):
        # 更新用户信息
        profile_data = validated_data.pop('profile', {})
        instance = super().update(instance, validated_data)

        # 更新用户扩展信息
        if profile_data:
            profile, created = UserProfile.objects.get_or_create(user=instance)
            for key, value in profile_data.items():
                setattr(profile, key, value)
            profile.save()

        return instance


# 用户创建序列化器
class UserCreateSerializer(serializers.ModelSerializer):
    profile = UserProfileSerializer(required=False)
    password = serializers.CharField(write_only=True, required=True, style={'input_type': 'password'})

    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'password', 'is_active', 'is_staff', 'profile']

    def create(self, validated_data):
        profile_data = validated_data.pop('profile', {})
        password = validated_data.pop('password')
        
        # 创建用户
        user = User.objects.create(**validated_data)
        user.set_password(password)
        user.save()

        # 创建用户扩展信息
        if profile_data:
            UserProfile.objects.create(user=user, **profile_data)

        return user
