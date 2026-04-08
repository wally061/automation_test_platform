from rest_framework import serializers
from .models import (
    WebTestSuite,
    WebTestCase,
    WebElement,
    WebTestStep,
    WebScript,
    WebTestResult
)


# Web测试套件序列化器
class WebTestSuiteSerializer(serializers.ModelSerializer):
    class Meta:
        model = WebTestSuite
        fields = '__all__'


# Web测试用例序列化器
class WebTestCaseSerializer(serializers.ModelSerializer):
    class Meta:
        model = WebTestCase
        fields = '__all__'


# 页面元素序列化器
class WebElementSerializer(serializers.ModelSerializer):
    class Meta:
        model = WebElement
        fields = '__all__'


# Web测试步骤序列化器
class WebTestStepSerializer(serializers.ModelSerializer):
    class Meta:
        model = WebTestStep
        fields = '__all__'


# Web测试脚本序列化器
class WebScriptSerializer(serializers.ModelSerializer):
    class Meta:
        model = WebScript
        fields = '__all__'


# Web测试结果序列化器
class WebTestResultSerializer(serializers.ModelSerializer):
    class Meta:
        model = WebTestResult
        fields = '__all__'
