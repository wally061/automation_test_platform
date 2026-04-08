from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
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
from .serializers import (
    MobileDeviceSerializer,
    AppTestSuiteSerializer,
    AppInfoSerializer,
    AppTestCaseSerializer,
    AppElementSerializer,
    AppTestStepSerializer,
    AppScriptSerializer,
    AppTestResultSerializer
)


# 移动设备视图集
class MobileDeviceViewSet(viewsets.ModelViewSet):
    queryset = MobileDevice.objects.all()
    serializer_class = MobileDeviceSerializer
    
    # 设备状态更新操作
    @action(detail=True, methods=['post'], url_path='update-status')
    def update_status(self, request, pk=None):
        device = self.get_object()
        new_status = request.data.get('status')
        if new_status and new_status in dict(MobileDevice.STATUS_CHOICES):
            device.status = new_status
            device.save()
            return Response({'status': 'success', 'message': '设备状态已更新'})
        return Response({'status': 'error', 'message': '无效的状态值'}, status=status.HTTP_400_BAD_REQUEST)
    
    # 设备心跳检测
    @action(detail=True, methods=['post'], url_path='heartbeat')
    def heartbeat(self, request, pk=None):
        device = self.get_object()
        device.status = 'online'  # 更新状态为在线
        device.save()
        return Response({'status': 'success', 'message': '心跳检测成功'})


# APP测试套件视图集
class AppTestSuiteViewSet(viewsets.ModelViewSet):
    queryset = AppTestSuite.objects.all()
    serializer_class = AppTestSuiteSerializer


# APP应用信息视图集
class AppInfoViewSet(viewsets.ModelViewSet):
    queryset = AppInfo.objects.all()
    serializer_class = AppInfoSerializer


# APP测试用例视图集
class AppTestCaseViewSet(viewsets.ModelViewSet):
    queryset = AppTestCase.objects.all()
    serializer_class = AppTestCaseSerializer
    
    # 执行测试用例
    @action(detail=True, methods=['post'], url_path='execute')
    def execute_test_case(self, request, pk=None):
        test_case = self.get_object()
        # 这里将在后续实现具体的测试执行逻辑
        return Response({'status': 'execution started', 'test_case_id': test_case.id})
    
    # 录制脚本
    @action(detail=True, methods=['post'], url_path='record')
    def record_script(self, request, pk=None):
        test_case = self.get_object()
        # 这里将在后续实现具体的脚本录制逻辑
        return Response({'status': 'recording started', 'test_case_id': test_case.id})


# APP页面元素视图集
class AppElementViewSet(viewsets.ModelViewSet):
    queryset = AppElement.objects.all()
    serializer_class = AppElementSerializer


# APP测试步骤视图集
class AppTestStepViewSet(viewsets.ModelViewSet):
    queryset = AppTestStep.objects.all()
    serializer_class = AppTestStepSerializer


# APP测试脚本视图集
class AppScriptViewSet(viewsets.ModelViewSet):
    queryset = AppScript.objects.all()
    serializer_class = AppScriptSerializer


# APP测试结果视图集
class AppTestResultViewSet(viewsets.ModelViewSet):
    queryset = AppTestResult.objects.all()
    serializer_class = AppTestResultSerializer

