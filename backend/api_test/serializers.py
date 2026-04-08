from rest_framework import serializers
from django.contrib.auth.models import User
from .models import (
    ApiEnvironment,
    ApiTestSuite,
    ApiTestCase,
    ApiAssertion,
    ApiTestResult
)


# API测试环境序列化器
class ApiEnvironmentSerializer(serializers.ModelSerializer):
    created_by_name = serializers.SerializerMethodField()

    class Meta:
        model = ApiEnvironment
        fields = ['id', 'name', 'base_url', 'description', 'is_active', 'created_by', 'created_by_name', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_by', 'created_at', 'updated_at']

    def get_created_by_name(self, obj):
        return obj.created_by.username if obj.created_by else None

    def create(self, validated_data):
        # 设置创建人为当前用户
        validated_data['created_by'] = self.context['request'].user
        return super().create(validated_data)


# API测试集序列化器
class ApiTestSuiteSerializer(serializers.ModelSerializer):
    created_by_name = serializers.SerializerMethodField()
    test_case_count = serializers.SerializerMethodField()

    class Meta:
        model = ApiTestSuite
        fields = ['id', 'name', 'description', 'created_by', 'created_by_name', 'created_at', 'updated_at', 'test_case_count']
        read_only_fields = ['id', 'created_by', 'created_at', 'updated_at', 'test_case_count']

    def get_created_by_name(self, obj):
        return obj.created_by.username if obj.created_by else None

    def get_test_case_count(self, obj):
        return obj.test_cases.count()

    def create(self, validated_data):
        # 设置创建人为当前用户
        validated_data['created_by'] = self.context['request'].user
        return super().create(validated_data)


# API断言序列化器
class ApiAssertionSerializer(serializers.ModelSerializer):
    class Meta:
        model = ApiAssertion
        fields = ['id', 'test_case', 'assertion_type', 'field', 'expected_value', 'description', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


# API测试用例序列化器
class ApiTestCaseSerializer(serializers.ModelSerializer):
    assertions = ApiAssertionSerializer(many=True, read_only=True)
    suite_name = serializers.SerializerMethodField()
    environment_name = serializers.SerializerMethodField()
    created_by_name = serializers.SerializerMethodField()

    class Meta:
        model = ApiTestCase
        fields = [
            'id', 'name', 'description', 'suite', 'suite_name', 'environment', 'environment_name', 
            'method', 'url', 'headers', 'params', 'body', 'body_type', 'timeout', 'is_active',
            'created_by', 'created_by_name', 'created_at', 'updated_at', 'assertions'
        ]
        read_only_fields = ['id', 'created_by', 'created_at', 'updated_at']

    def get_suite_name(self, obj):
        return obj.suite.name if obj.suite else None

    def get_environment_name(self, obj):
        return obj.environment.name if obj.environment else None

    def get_created_by_name(self, obj):
        return obj.created_by.username if obj.created_by else None

    def create(self, validated_data):
        # 设置创建人为当前用户
        validated_data['created_by'] = self.context['request'].user
        return super().create(validated_data)


# API测试结果序列化器
class ApiTestResultSerializer(serializers.ModelSerializer):
    test_case_name = serializers.SerializerMethodField()
    environment_name = serializers.SerializerMethodField()

    class Meta:
        model = ApiTestResult
        fields = [
            'id', 'test_case', 'test_case_name', 'environment', 'environment_name', 'status',
            'response_status_code', 'response_time', 'response_headers', 'response_body',
            'error_message', 'created_at'
        ]
        read_only_fields = ['id', 'created_at']

    def get_test_case_name(self, obj):
        return obj.test_case.name if obj.test_case else None

    def get_environment_name(self, obj):
        return obj.environment.name if obj.environment else None