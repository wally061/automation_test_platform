from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import MobileDevice, AppInfo, AppTestCase, AppTestSuite
from .serializers import MobileDeviceSerializer, AppInfoSerializer, AppTestCaseSerializer, AppTestSuiteSerializer
import time
from datetime import datetime

# 移动设备视图集
class MobileDeviceViewSet(viewsets.ModelViewSet):
    queryset = MobileDevice.objects.all()
    serializer_class = MobileDeviceSerializer
    permission_classes = [IsAuthenticated]
    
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

# APP应用信息视图集
class AppInfoViewSet(viewsets.ModelViewSet):
    queryset = AppInfo.objects.all()
    serializer_class = AppInfoSerializer
    permission_classes = [IsAuthenticated]

# APP测试用例视图集
class AppTestCaseViewSet(viewsets.ModelViewSet):
    queryset = AppTestCase.objects.all()
    serializer_class = AppTestCaseSerializer
    permission_classes = [IsAuthenticated]
    
    # 执行单个测试用例
    @action(detail=True, methods=['post'], url_path='execute')
    def execute_test_case(self, request, pk=None):
        test_case = self.get_object()
        device_id = request.data.get('device_id')
        
        if not device_id:
            return Response({'status': 'error', 'message': '请指定测试设备'}, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            device = MobileDevice.objects.get(id=device_id)
            if device.status != 'online':
                return Response({'status': 'error', 'message': '设备不在线'}, status=status.HTTP_400_BAD_REQUEST)
        except MobileDevice.DoesNotExist:
            return Response({'status': 'error', 'message': '设备不存在'}, status=status.HTTP_404_NOT_FOUND)
        
        # 模拟执行测试
        start_time = datetime.now()
        time.sleep(1)  # 模拟执行时间
        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()
        
        # 随机生成测试结果
        test_result = 'pass' if time.time() % 2 == 0 else 'fail'
        
        # 更新测试用例状态
        test_case.status = test_result
        test_case.actual_result = f'在设备 {device.name} 上执行测试，耗时 {duration:.2f} 秒'
        test_case.save()
        
        return Response({
            'status': 'success',
            'test_case_id': test_case.id,
            'test_case_name': test_case.name,
            'device_id': device.id,
            'device_name': device.name,
            'start_time': start_time.isoformat(),
            'end_time': end_time.isoformat(),
            'duration': duration,
            'result': test_result
        })
    
    # 批量执行测试用例
    @action(detail=False, methods=['post'], url_path='batch-execute')
    def batch_execute_test_cases(self, request):
        test_case_ids = request.data.get('test_case_ids', [])
        device_id = request.data.get('device_id')
        
        if not test_case_ids:
            return Response({'status': 'error', 'message': '请选择测试用例'}, status=status.HTTP_400_BAD_REQUEST)
        
        if not device_id:
            return Response({'status': 'error', 'message': '请指定测试设备'}, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            device = MobileDevice.objects.get(id=device_id)
            if device.status != 'online':
                return Response({'status': 'error', 'message': '设备不在线'}, status=status.HTTP_400_BAD_REQUEST)
        except MobileDevice.DoesNotExist:
            return Response({'status': 'error', 'message': '设备不存在'}, status=status.HTTP_404_NOT_FOUND)
        
        test_cases = AppTestCase.objects.filter(id__in=test_case_ids, is_active=True)
        if not test_cases:
            return Response({'status': 'error', 'message': '没有找到有效的测试用例'}, status=status.HTTP_404_NOT_FOUND)
        
        results = []
        overall_status = 'pass'
        
        for test_case in test_cases:
            # 模拟执行测试
            start_time = datetime.now()
            time.sleep(0.5)  # 模拟执行时间
            end_time = datetime.now()
            duration = (end_time - start_time).total_seconds()
            
            # 随机生成测试结果
            test_result = 'pass' if time.time() % 2 == 0 else 'fail'
            
            # 更新测试用例状态
            test_case.status = test_result
            test_case.actual_result = f'在设备 {device.name} 上执行测试，耗时 {duration:.2f} 秒'
            test_case.save()
            
            if test_result == 'fail':
                overall_status = 'fail'
            
            results.append({
                'test_case_id': test_case.id,
                'test_case_name': test_case.name,
                'start_time': start_time.isoformat(),
                'end_time': end_time.isoformat(),
                'duration': duration,
                'result': test_result
            })
        
        return Response({
            'status': overall_status,
            'total_test_cases': len(test_cases),
            'pass_count': len([r for r in results if r['result'] == 'pass']),
            'fail_count': len([r for r in results if r['result'] == 'fail']),
            'device_id': device.id,
            'device_name': device.name,
            'results': results
        })

# APP测试集视图集
class AppTestSuiteViewSet(viewsets.ModelViewSet):
    queryset = AppTestSuite.objects.all()
    serializer_class = AppTestSuiteSerializer
    permission_classes = [IsAuthenticated]
    
    # 执行整个测试集
    @action(detail=True, methods=['post'], url_path='execute')
    def execute_test_suite(self, request, pk=None):
        test_suite = self.get_object()
        device_id = request.data.get('device_id')
        
        if not device_id:
            return Response({'status': 'error', 'message': '请指定测试设备'}, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            device = MobileDevice.objects.get(id=device_id)
            if device.status != 'online':
                return Response({'status': 'error', 'message': '设备不在线'}, status=status.HTTP_400_BAD_REQUEST)
        except MobileDevice.DoesNotExist:
            return Response({'status': 'error', 'message': '设备不存在'}, status=status.HTTP_404_NOT_FOUND)
        
        test_cases = test_suite.test_cases.filter(is_active=True)
        if not test_cases:
            return Response({'status': 'error', 'message': '测试集中没有有效的测试用例'}, status=status.HTTP_404_NOT_FOUND)
        
        results = []
        overall_status = 'pass'
        
        for test_case in test_cases:
            # 模拟执行测试
            start_time = datetime.now()
            time.sleep(0.5)  # 模拟执行时间
            end_time = datetime.now()
            duration = (end_time - start_time).total_seconds()
            
            # 随机生成测试结果
            test_result = 'pass' if time.time() % 2 == 0 else 'fail'
            
            # 更新测试用例状态
            test_case.status = test_result
            test_case.actual_result = f'在设备 {device.name} 上执行测试，耗时 {duration:.2f} 秒'
            test_case.save()
            
            if test_result == 'fail':
                overall_status = 'fail'
            
            results.append({
                'test_case_id': test_case.id,
                'test_case_name': test_case.name,
                'start_time': start_time.isoformat(),
                'end_time': end_time.isoformat(),
                'duration': duration,
                'result': test_result
            })
        
        # 更新测试集状态
        test_suite.status = overall_status
        test_suite.save()
        
        return Response({
            'status': overall_status,
            'test_suite_id': test_suite.id,
            'test_suite_name': test_suite.name,
            'total_test_cases': len(test_cases),
            'pass_count': len([r for r in results if r['result'] == 'pass']),
            'fail_count': len([r for r in results if r['result'] == 'fail']),
            'device_id': device.id,
            'device_name': device.name,
            'results': results
        })
