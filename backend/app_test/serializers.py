from rest_framework import serializers
from .models import (
    MobileDevice,
    AppTestSuite,
    AppInfo,
    AppTestCase,
    AppElement,
    AppTestStep,
    AppScript,
    AppTestResult
)


# 移动设备序列化器
class MobileDeviceSerializer(serializers.ModelSerializer):
    class Meta:
        model = MobileDevice
        fields = '__all__'


# APP测试套件序列化器
class AppTestSuiteSerializer(serializers.ModelSerializer):
    class Meta:
        model = AppTestSuite
        fields = '__all__'


# APP应用信息序列化器
class AppInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = AppInfo
        fields = '__all__'


# APP页面元素序列化器
class AppElementSerializer(serializers.ModelSerializer):
    class Meta:
        model = AppElement
        fields = '__all__'


# APP测试步骤序列化器
class AppTestStepSerializer(serializers.ModelSerializer):
    class Meta:
        model = AppTestStep
        fields = '__all__'


# APP测试脚本序列化器
class AppScriptSerializer(serializers.ModelSerializer):
    class Meta:
        model = AppScript
        fields = '__all__'


# APP测试结果序列化器
class AppTestResultSerializer(serializers.ModelSerializer):
    class Meta:
        model = AppTestResult
        fields = '__all__'


# APP测试用例序列化器（包含嵌套元素和步骤）
class AppTestCaseSerializer(serializers.ModelSerializer):
    elements = AppElementSerializer(many=True, read_only=True)
    steps = AppTestStepSerializer(many=True, read_only=True)
    script = AppScriptSerializer(read_only=True)
    results = AppTestResultSerializer(many=True, read_only=True)
    
    class Meta:
        model = AppTestCase
        fields = '__all__'
