from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import (
    WebTestSuite,
    WebTestCase,
    WebElement,
    WebTestStep,
    WebScript,
    WebTestResult
)
from .serializers import (
    WebTestSuiteSerializer,
    WebTestCaseSerializer,
    WebElementSerializer,
    WebTestStepSerializer,
    WebScriptSerializer,
    WebTestResultSerializer
)
from .utils import execute_single_test_case


# Web测试套件视图
class WebTestSuiteViewSet(viewsets.ModelViewSet):
    queryset = WebTestSuite.objects.all()
    serializer_class = WebTestSuiteSerializer
    permission_classes = [permissions.IsAuthenticated]

    @action(detail=True, methods=['post'], url_path='execute')
    def execute_test_suite(self, request, pk=None):
        """执行整个测试套件"""
        test_suite = self.get_object()
        test_cases = test_suite.test_cases.filter(status='active')
        
        # 获取浏览器信息
        browser = request.data.get('browser', 'chrome')
        
        results = []
        overall_status = 'pass'
        
        for test_case in test_cases:
            try:
                # 这里可以扩展为实际的Web测试执行逻辑
                # 目前先模拟执行
                result = execute_single_test_case(test_case, browser)
                results.append(result)
                
                if result['status'] != 'pass':
                    overall_status = 'fail'
            except Exception as e:
                results.append({
                    'test_case_id': test_case.id,
                    'test_case_name': test_case.name,
                    'status': 'error',
                    'error_message': str(e)
                })
                overall_status = 'fail'
        
        return Response({
            'status': overall_status,
            'test_suite_id': test_suite.id,
            'total_test_cases': len(test_cases),
            'results': results
        }, status=status.HTTP_200_OK)


# Web测试用例视图
class WebTestCaseViewSet(viewsets.ModelViewSet):
    queryset = WebTestCase.objects.all()
    serializer_class = WebTestCaseSerializer
    permission_classes = [permissions.IsAuthenticated]

    @action(detail=True, methods=['post'], url_path='execute')
    def execute_test_case(self, request, pk=None):
        """执行单个测试用例"""
        test_case = self.get_object()
        browser = request.data.get('browser', test_case.browser)
        
        try:
            result = execute_single_test_case(test_case, browser)
            
            return Response({
                'status': result['status'],
                'test_case_id': test_case.id,
                'results': [result]
            }, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({
                'status': 'error',
                'error_message': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    @action(detail=False, methods=['post'], url_path='batch-execute')
    def batch_execute_test_cases(self, request):
        """批量执行测试用例"""
        test_case_ids = request.data.get('test_case_ids', [])
        browser = request.data.get('browser', 'chrome')
        
        if not test_case_ids:
            return Response({'error': '请至少选择一个测试用例'}, status=status.HTTP_400_BAD_REQUEST)
        
        test_cases = WebTestCase.objects.filter(id__in=test_case_ids, status='active')
        
        if len(test_cases) != len(test_case_ids):
            return Response({'error': '部分测试用例不存在或已停用'}, status=status.HTTP_400_BAD_REQUEST)
        
        results = []
        overall_status = 'pass'
        
        for test_case in test_cases:
            try:
                result = execute_single_test_case(test_case, browser)
                results.append(result)
                
                if result['status'] != 'pass':
                    overall_status = 'fail'
            except Exception as e:
                results.append({
                    'test_case_id': test_case.id,
                    'test_case_name': test_case.name,
                    'status': 'error',
                    'error_message': str(e)
                })
                overall_status = 'fail'
        
        return Response({
            'status': overall_status,
            'total_test_cases': len(test_cases),
            'results': results
        }, status=status.HTTP_200_OK)

    @action(detail=True, methods=['post'], url_path='record')
    def record_script(self, request, pk=None):
        """开始录制测试脚本"""
        test_case = self.get_object()
        
        # 这里可以扩展为实际的脚本录制逻辑
        # 目前先模拟录制功能
        try:
            # 创建或更新测试脚本
            script, created = WebScript.objects.get_or_create(test_case=test_case)
            script.script_type = 'recorded'
            # 模拟录制的脚本内容
            script.content = f"""from selenium import webdriver
from selenium.webdriver.common.by import By

# 测试用例: {test_case.name}
driver = webdriver.{test_case.browser.capitalize()}()

# 步骤1: 打开页面
driver.get('{test_case.url}')

# 录制的操作将被添加在这里

# 关闭浏览器
driver.quit()
"""
            script.save()
            
            return Response({
                'status': 'recording started',
                'script_id': script.id
            }, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({
                'status': 'error',
                'error_message': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


# 页面元素视图
class WebElementViewSet(viewsets.ModelViewSet):
    queryset = WebElement.objects.all()
    serializer_class = WebElementSerializer
    permission_classes = [permissions.IsAuthenticated]


# Web测试步骤视图
class WebTestStepViewSet(viewsets.ModelViewSet):
    queryset = WebTestStep.objects.all()
    serializer_class = WebTestStepSerializer
    permission_classes = [permissions.IsAuthenticated]


# Web测试脚本视图
class WebScriptViewSet(viewsets.ModelViewSet):
    queryset = WebScript.objects.all()
    serializer_class = WebScriptSerializer
    permission_classes = [permissions.IsAuthenticated]

    @action(detail=True, methods=['post'], url_path='generate')
    def generate_script(self, request, pk=None):
        # 后续实现脚本生成逻辑
        return Response({'status': 'script generated'}, status=status.HTTP_200_OK)


# Web测试结果视图
class WebTestResultViewSet(viewsets.ModelViewSet):
    queryset = WebTestResult.objects.all()
    serializer_class = WebTestResultSerializer
    permission_classes = [permissions.IsAuthenticated]
