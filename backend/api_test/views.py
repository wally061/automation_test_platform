from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
import requests
import json
import re
from jsonpath import jsonpath

from .models import (
    ApiEnvironment,
    ApiTestSuite,
    ApiTestCase,
    ApiAssertion,
    ApiTestResult
)
from .serializers import (
    ApiEnvironmentSerializer,
    ApiTestSuiteSerializer,
    ApiTestCaseSerializer,
    ApiAssertionSerializer,
    ApiTestResultSerializer
)


# API测试环境视图集
class ApiEnvironmentViewSet(viewsets.ModelViewSet):
    queryset = ApiEnvironment.objects.all()
    serializer_class = ApiEnvironmentSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['is_active']


# API测试集视图集
class ApiTestSuiteViewSet(viewsets.ModelViewSet):
    queryset = ApiTestSuite.objects.all()
    serializer_class = ApiTestSuiteSerializer
    permission_classes = [permissions.IsAuthenticated]

    @action(detail=True, methods=['post'], url_path='execute')
    def execute_test_suite(self, request, pk=None):
        """执行整个测试集"""
        test_suite = self.get_object()
        test_cases = test_suite.test_cases.filter(is_active=True)
        
        # 获取环境
        environment = None
        if 'environment_id' in request.data:
            try:
                environment = ApiEnvironment.objects.get(id=request.data['environment_id'])
            except ApiEnvironment.DoesNotExist:
                return Response({'error': '指定的测试环境不存在'}, status=status.HTTP_400_BAD_REQUEST)
        
        results = []
        overall_status = 'pass'
        
        for test_case in test_cases:
            # 使用测试用例的execute_test_case方法执行
            test_case_environment = environment or test_case.environment
            
            if not test_case_environment:
                results.append({
                    'test_case_id': test_case.id,
                    'test_case_name': test_case.name,
                    'status': 'error',
                    'error_message': '未指定测试环境'
                })
                overall_status = 'fail'
                continue
            
            try:
                # 构建请求参数
                request_kwargs = {
                    'url': test_case.url,
                    'method': test_case.method,
                    'headers': test_case.headers or {},
                    'timeout': test_case.timeout,
                }
                
                # 根据请求体类型处理请求体
                if test_case.body:
                    if test_case.body_type == 'json':
                        try:
                            request_kwargs['json'] = json.loads(test_case.body)
                        except json.JSONDecodeError:
                            results.append({
                                'test_case_id': test_case.id,
                                'test_case_name': test_case.name,
                                'status': 'error',
                                'error_message': 'JSON请求体格式错误'
                            })
                            overall_status = 'fail'
                            continue
                    elif test_case.body_type == 'form':
                        request_kwargs['data'] = json.loads(test_case.body)
                    else:
                        request_kwargs['data'] = test_case.body
                
                # 添加查询参数
                if test_case.params:
                    request_kwargs['params'] = test_case.params
                
                # 发送请求
                response = requests.request(**request_kwargs)
                response_time = response.elapsed.total_seconds() * 1000  # 转换为毫秒
                
                # 执行断言
                all_passed = True
                assertion_results = []
                
                for assertion in test_case.assertions.all():
                    passed = False
                    actual_value = None
                    error_msg = None
                    
                    try:
                        if assertion.assertion_type == 'status_code':
                            actual_value = response.status_code
                            expected_value = int(assertion.expected_value)
                            passed = actual_value == expected_value
                        
                        elif assertion.assertion_type in ['equals', 'contains', 'not_equals', 'not_contains', 
                                                       'greater_than', 'less_than', 'greater_than_or_equal', 
                                                       'less_than_or_equal']:
                            # 尝试解析响应为JSON
                            try:
                                response_json = response.json()
                                if assertion.field:
                                    # 使用JSONPath获取字段值
                                    json_path_result = jsonpath(response_json, assertion.field)
                                    if json_path_result:
                                        actual_value = json_path_result[0]
                                    else:
                                        error_msg = f"字段路径 {assertion.field} 不存在"
                                        passed = False
                                else:
                                    actual_value = response_json
                            except json.JSONDecodeError:
                                # 响应不是JSON格式，使用原始文本
                                if assertion.field:
                                    error_msg = f"无法在非JSON响应中查找字段 {assertion.field}"
                                    passed = False
                                else:
                                    actual_value = response.text
                        
                        if passed and assertion.assertion_type != 'status_code':
                            if assertion.assertion_type == 'equals':
                                passed = str(actual_value) == assertion.expected_value
                            elif assertion.assertion_type == 'contains':
                                passed = assertion.expected_value in str(actual_value)
                            elif assertion.assertion_type == 'not_equals':
                                passed = str(actual_value) != assertion.expected_value
                            elif assertion.assertion_type == 'not_contains':
                                passed = assertion.expected_value not in str(actual_value)
                            elif assertion.assertion_type == 'greater_than':
                                passed = float(actual_value) > float(assertion.expected_value)
                            elif assertion.assertion_type == 'less_than':
                                passed = float(actual_value) < float(assertion.expected_value)
                            elif assertion.assertion_type == 'greater_than_or_equal':
                                passed = float(actual_value) >= float(assertion.expected_value)
                            elif assertion.assertion_type == 'less_than_or_equal':
                                passed = float(actual_value) <= float(assertion.expected_value)
                        
                        elif assertion.assertion_type == 'regex':
                            passed = bool(re.search(assertion.expected_value, response.text))
                        
                        elif assertion.assertion_type == 'json_path':
                            try:
                                response_json = response.json()
                                json_path_result = jsonpath(response_json, assertion.field)
                                passed = json_path_result is not False
                            except json.JSONDecodeError:
                                passed = False
                                error_msg = "响应不是JSON格式"
                    
                    except Exception as e:
                        passed = False
                        error_msg = str(e)
                    
                    assertion_results.append({
                        'id': assertion.id,
                        'assertion_type': assertion.assertion_type,
                        'field': assertion.field,
                        'expected_value': assertion.expected_value,
                        'actual_value': actual_value,
                        'passed': passed,
                        'error_msg': error_msg
                    })
                    
                    if not passed:
                        all_passed = False
                
                # 保存测试结果
                test_result = ApiTestResult.objects.create(
                    test_case=test_case,
                    environment=test_case_environment,
                    status='pass' if all_passed else 'fail',
                    response_status_code=response.status_code,
                    response_time=response_time,
                    response_headers=dict(response.headers),
                    response_body=response.text
                )
                
                results.append({
                    'test_case_id': test_case.id,
                    'test_case_name': test_case.name,
                    'status': test_result.status,
                    'test_result_id': test_result.id,
                    'response_status_code': response.status_code,
                    'response_time': response_time,
                    'assertion_results': assertion_results
                })
                
                if test_result.status != 'pass':
                    overall_status = 'fail'
            
            except requests.exceptions.RequestException as e:
                # 保存错误结果
                test_result = ApiTestResult.objects.create(
                    test_case=test_case,
                    environment=test_case_environment,
                    status='error',
                    error_message=str(e)
                )
                
                results.append({
                    'test_case_id': test_case.id,
                    'test_case_name': test_case.name,
                    'status': 'error',
                    'test_result_id': test_result.id,
                    'error_message': str(e)
                })
                overall_status = 'fail'
        
        return Response({
            'status': overall_status,
            'test_suite_id': test_suite.id,
            'test_suite_name': test_suite.name,
            'total_test_cases': len(test_cases),
            'results': results
        }, status=status.HTTP_200_OK)


# API测试用例视图集
class ApiTestCaseViewSet(viewsets.ModelViewSet):
    queryset = ApiTestCase.objects.all()
    serializer_class = ApiTestCaseSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['is_active', 'method', 'suite', 'environment']

    @action(detail=False, methods=['post'], url_path='batch-execute')
    def batch_execute_test_cases(self, request):
        """批量执行测试用例"""
        test_case_ids = request.data.get('test_case_ids', [])
        
        if not test_case_ids:
            return Response({'error': '未提供测试用例ID列表'}, status=status.HTTP_400_BAD_REQUEST)
        
        # 获取环境
        environment = None
        if 'environment_id' in request.data:
            try:
                environment = ApiEnvironment.objects.get(id=request.data['environment_id'])
            except ApiEnvironment.DoesNotExist:
                return Response({'error': '指定的测试环境不存在'}, status=status.HTTP_400_BAD_REQUEST)
        
        test_cases = ApiTestCase.objects.filter(id__in=test_case_ids, is_active=True)
        results = []
        overall_status = 'pass'
        
        for test_case in test_cases:
            # 使用测试用例的execute_test_case方法执行
            test_case_environment = environment or test_case.environment
            
            if not test_case_environment:
                results.append({
                    'test_case_id': test_case.id,
                    'test_case_name': test_case.name,
                    'status': 'error',
                    'error_message': '未指定测试环境'
                })
                overall_status = 'fail'
                continue
            
            try:
                # 构建请求参数
                request_kwargs = {
                    'url': test_case.url,
                    'method': test_case.method,
                    'headers': test_case.headers or {},
                    'timeout': test_case.timeout,
                }
                
                # 根据请求体类型处理请求体
                if test_case.body:
                    if test_case.body_type == 'json':
                        try:
                            request_kwargs['json'] = json.loads(test_case.body)
                        except json.JSONDecodeError:
                            results.append({
                                'test_case_id': test_case.id,
                                'test_case_name': test_case.name,
                                'status': 'error',
                                'error_message': 'JSON请求体格式错误'
                            })
                            overall_status = 'fail'
                            continue
                    elif test_case.body_type == 'form':
                        request_kwargs['data'] = json.loads(test_case.body)
                    else:
                        request_kwargs['data'] = test_case.body
                
                # 添加查询参数
                if test_case.params:
                    request_kwargs['params'] = test_case.params
                
                # 发送请求
                response = requests.request(**request_kwargs)
                response_time = response.elapsed.total_seconds() * 1000  # 转换为毫秒
                
                # 执行断言
                all_passed = True
                assertion_results = []
                
                for assertion in test_case.assertions.all():
                    passed = False
                    actual_value = None
                    error_msg = None
                    
                    try:
                        if assertion.assertion_type == 'status_code':
                            actual_value = response.status_code
                            expected_value = int(assertion.expected_value)
                            passed = actual_value == expected_value
                        
                        elif assertion.assertion_type in ['equals', 'contains', 'not_equals', 'not_contains', 
                                                       'greater_than', 'less_than', 'greater_than_or_equal', 
                                                       'less_than_or_equal']:
                            # 尝试解析响应为JSON
                            try:
                                response_json = response.json()
                                if assertion.field:
                                    # 使用JSONPath获取字段值
                                    json_path_result = jsonpath(response_json, assertion.field)
                                    if json_path_result:
                                        actual_value = json_path_result[0]
                                    else:
                                        error_msg = f"字段路径 {assertion.field} 不存在"
                                        passed = False
                                else:
                                    actual_value = response_json
                            except json.JSONDecodeError:
                                # 响应不是JSON格式，使用原始文本
                                if assertion.field:
                                    error_msg = f"无法在非JSON响应中查找字段 {assertion.field}"
                                    passed = False
                                else:
                                    actual_value = response.text
                        
                        if passed and assertion.assertion_type != 'status_code':
                            if assertion.assertion_type == 'equals':
                                passed = str(actual_value) == assertion.expected_value
                            elif assertion.assertion_type == 'contains':
                                passed = assertion.expected_value in str(actual_value)
                            elif assertion.assertion_type == 'not_equals':
                                passed = str(actual_value) != assertion.expected_value
                            elif assertion.assertion_type == 'not_contains':
                                passed = assertion.expected_value not in str(actual_value)
                            elif assertion.assertion_type == 'greater_than':
                                passed = float(actual_value) > float(assertion.expected_value)
                            elif assertion.assertion_type == 'less_than':
                                passed = float(actual_value) < float(assertion.expected_value)
                            elif assertion.assertion_type == 'greater_than_or_equal':
                                passed = float(actual_value) >= float(assertion.expected_value)
                            elif assertion.assertion_type == 'less_than_or_equal':
                                passed = float(actual_value) <= float(assertion.expected_value)
                        
                        elif assertion.assertion_type == 'regex':
                            passed = bool(re.search(assertion.expected_value, response.text))
                        
                        elif assertion.assertion_type == 'json_path':
                            try:
                                response_json = response.json()
                                json_path_result = jsonpath(response_json, assertion.field)
                                passed = json_path_result is not False
                            except json.JSONDecodeError:
                                passed = False
                                error_msg = "响应不是JSON格式"
                    
                    except Exception as e:
                        passed = False
                        error_msg = str(e)
                    
                    assertion_results.append({
                        'id': assertion.id,
                        'assertion_type': assertion.assertion_type,
                        'field': assertion.field,
                        'expected_value': assertion.expected_value,
                        'actual_value': actual_value,
                        'passed': passed,
                        'error_msg': error_msg
                    })
                    
                    if not passed:
                        all_passed = False
                
                # 保存测试结果
                test_result = ApiTestResult.objects.create(
                    test_case=test_case,
                    environment=test_case_environment,
                    status='pass' if all_passed else 'fail',
                    response_status_code=response.status_code,
                    response_time=response_time,
                    response_headers=dict(response.headers),
                    response_body=response.text
                )
                
                results.append({
                    'test_case_id': test_case.id,
                    'test_case_name': test_case.name,
                    'status': test_result.status,
                    'test_result_id': test_result.id,
                    'response_status_code': response.status_code,
                    'response_time': response_time,
                    'assertion_results': assertion_results
                })
                
                if test_result.status != 'pass':
                    overall_status = 'fail'
            
            except requests.exceptions.RequestException as e:
                # 保存错误结果
                test_result = ApiTestResult.objects.create(
                    test_case=test_case,
                    environment=test_case_environment,
                    status='error',
                    error_message=str(e)
                )
                
                results.append({
                    'test_case_id': test_case.id,
                    'test_case_name': test_case.name,
                    'status': 'error',
                    'test_result_id': test_result.id,
                    'error_message': str(e)
                })
                overall_status = 'fail'
        
        return Response({
            'status': overall_status,
            'total_test_cases': len(test_cases),
            'results': results
        }, status=status.HTTP_200_OK)

    @action(detail=True, methods=['post'], url_path='execute')
    def execute_test_case(self, request, pk=None):
        """执行单个API测试用例"""
        test_case = self.get_object()
        environment = test_case.environment
        
        # 如果请求中指定了环境，则使用指定的环境
        if 'environment_id' in request.data:
            try:
                environment = ApiEnvironment.objects.get(id=request.data['environment_id'])
            except ApiEnvironment.DoesNotExist:
                return Response({'error': '指定的测试环境不存在'}, status=status.HTTP_400_BAD_REQUEST)
        
        if not environment:
            return Response({'error': '测试用例未关联测试环境且未指定环境'}, status=status.HTTP_400_BAD_REQUEST)
        
        # 构建完整的请求URL
        url = test_case.url
        if not url.startswith('http'):
            # 如果URL不是完整URL，则使用环境的基础URL
            base_url = environment.base_url.rstrip('/')
            url = f"{base_url}/{url.lstrip('/')}"
        
        # 构建请求参数
        request_kwargs = {
            'url': url,
            'method': test_case.method,
            'headers': test_case.headers or {},
            'timeout': test_case.timeout,
        }
        
        # 根据请求体类型处理请求体
        if test_case.body:
            if test_case.body_type == 'json':
                try:
                    request_kwargs['json'] = json.loads(test_case.body)
                except json.JSONDecodeError:
                    return Response({'error': 'JSON请求体格式错误'}, status=status.HTTP_400_BAD_REQUEST)
            elif test_case.body_type == 'form':
                request_kwargs['data'] = json.loads(test_case.body)
            else:
                request_kwargs['data'] = test_case.body
        
        # 添加查询参数
        if test_case.params:
            request_kwargs['params'] = test_case.params
        
        try:
            # 发送请求
            response = requests.request(**request_kwargs)
            response_time = response.elapsed.total_seconds() * 1000  # 转换为毫秒
            
            # 解析响应
            response_data = {
                'status_code': response.status_code,
                'headers': dict(response.headers),
                'body': response.text,
                'response_time': response_time
            }
            
            # 执行断言
            all_passed = True
            assertion_results = []
            
            for assertion in test_case.assertions.all():
                passed = False
                actual_value = None
                error_msg = None
                
                try:
                    if assertion.assertion_type == 'status_code':
                        actual_value = response.status_code
                        expected_value = int(assertion.expected_value)
                        passed = actual_value == expected_value
                    
                    elif assertion.assertion_type in ['equals', 'contains', 'not_equals', 'not_contains', 
                                                   'greater_than', 'less_than', 'greater_than_or_equal', 
                                                   'less_than_or_equal']:
                        # 尝试解析响应为JSON
                        try:
                            response_json = response.json()
                            if assertion.field:
                                # 使用JSONPath获取字段值
                                json_path_result = jsonpath(response_json, assertion.field)
                                if json_path_result:
                                    actual_value = json_path_result[0]
                                else:
                                    error_msg = f"字段路径 {assertion.field} 不存在"
                                    passed = False
                            else:
                                actual_value = response_json
                        except json.JSONDecodeError:
                            # 响应不是JSON格式，使用原始文本
                            if assertion.field:
                                error_msg = f"无法在非JSON响应中查找字段 {assertion.field}"
                                passed = False
                            else:
                                actual_value = response.text
                    
                    if passed and assertion.assertion_type != 'status_code':
                        if assertion.assertion_type == 'equals':
                            passed = str(actual_value) == assertion.expected_value
                        elif assertion.assertion_type == 'contains':
                            passed = assertion.expected_value in str(actual_value)
                        elif assertion.assertion_type == 'not_equals':
                            passed = str(actual_value) != assertion.expected_value
                        elif assertion.assertion_type == 'not_contains':
                            passed = assertion.expected_value not in str(actual_value)
                        elif assertion.assertion_type == 'greater_than':
                            passed = float(actual_value) > float(assertion.expected_value)
                        elif assertion.assertion_type == 'less_than':
                            passed = float(actual_value) < float(assertion.expected_value)
                        elif assertion.assertion_type == 'greater_than_or_equal':
                            passed = float(actual_value) >= float(assertion.expected_value)
                        elif assertion.assertion_type == 'less_than_or_equal':
                            passed = float(actual_value) <= float(assertion.expected_value)
                    
                    elif assertion.assertion_type == 'regex':
                        passed = bool(re.search(assertion.expected_value, response.text))
                    
                    elif assertion.assertion_type == 'json_path':
                        try:
                            response_json = response.json()
                            json_path_result = jsonpath(response_json, assertion.field)
                            passed = json_path_result is not False
                        except json.JSONDecodeError:
                            passed = False
                            error_msg = "响应不是JSON格式"
                
                except Exception as e:
                    passed = False
                    error_msg = str(e)
                
                assertion_results.append({
                    'id': assertion.id,
                    'assertion_type': assertion.assertion_type,
                    'field': assertion.field,
                    'expected_value': assertion.expected_value,
                    'actual_value': actual_value,
                    'passed': passed,
                    'error_msg': error_msg
                })
                
                if not passed:
                    all_passed = False
            
            # 保存测试结果
            test_result = ApiTestResult.objects.create(
                test_case=test_case,
                environment=environment,
                status='pass' if all_passed else 'fail',
                response_status_code=response.status_code,
                response_time=response_time,
                response_headers=dict(response.headers),
                response_body=response.text
            )
            
            # 返回测试结果
            return Response({
                'test_result_id': test_result.id,
                'status': test_result.status,
                'response_data': response_data,
                'assertion_results': assertion_results
            }, status=status.HTTP_200_OK)
            
        except requests.exceptions.RequestException as e:
            # 保存错误结果
            test_result = ApiTestResult.objects.create(
                test_case=test_case,
                environment=environment,
                status='error',
                error_message=str(e)
            )
            
            return Response({
                'test_result_id': test_result.id,
                'status': 'error',
                'error_message': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


# API断言视图集
class ApiAssertionViewSet(viewsets.ModelViewSet):
    queryset = ApiAssertion.objects.all()
    serializer_class = ApiAssertionSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['test_case', 'assertion_type']


# API测试结果视图集
class ApiTestResultViewSet(viewsets.ModelViewSet):
    queryset = ApiTestResult.objects.all()
    serializer_class = ApiTestResultSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['test_case', 'environment', 'status']
    ordering = ['-created_at']