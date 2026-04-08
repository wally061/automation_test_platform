from rest_framework import serializers
from .models import MobileDevice, AppInfo, AppTestCase, AppTestSuite

# 移动设备序列化器
class MobileDeviceSerializer(serializers.ModelSerializer):
    class Meta:
        model = MobileDevice
        fields = '__all__'

# APP应用信息序列化器
class AppInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = AppInfo
        fields = '__all__'

# APP测试用例序列化器
class AppTestCaseSerializer(serializers.ModelSerializer):
    class Meta:
        model = AppTestCase
        fields = '__all__'

# APP测试集序列化器
class AppTestSuiteSerializer(serializers.ModelSerializer):
    class Meta:
        model = AppTestSuite
        fields = '__all__'
