from django.db import models
from django.contrib.auth.models import User


# API测试环境模型
class ApiEnvironment(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name='环境名称')
    base_url = models.URLField(max_length=200, verbose_name='基础URL')
    description = models.TextField(blank=True, null=True, verbose_name='环境描述')
    is_active = models.BooleanField(default=True, verbose_name='是否激活')
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, verbose_name='创建人')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'API测试环境'
        verbose_name_plural = 'API测试环境管理'


# API测试集模型
class ApiTestSuite(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name='测试集名称')
    description = models.TextField(blank=True, null=True, verbose_name='测试集描述')
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, verbose_name='创建人')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'API测试集'
        verbose_name_plural = 'API测试集管理'


# API测试用例模型
class ApiTestCase(models.Model):
    METHOD_CHOICES = [
        ('GET', 'GET'),
        ('POST', 'POST'),
        ('PUT', 'PUT'),
        ('DELETE', 'DELETE'),
        ('PATCH', 'PATCH'),
        ('HEAD', 'HEAD'),
        ('OPTIONS', 'OPTIONS'),
    ]

    name = models.CharField(max_length=100, verbose_name='测试用例名称')
    description = models.TextField(blank=True, null=True, verbose_name='测试用例描述')
    suite = models.ForeignKey(ApiTestSuite, on_delete=models.SET_NULL, null=True, blank=True, related_name='test_cases', verbose_name='所属测试集')
    environment = models.ForeignKey(ApiEnvironment, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='测试环境')
    method = models.CharField(max_length=10, choices=METHOD_CHOICES, default='GET', verbose_name='请求方法')
    url = models.URLField(max_length=200, verbose_name='请求URL')
    headers = models.JSONField(default=dict, blank=True, verbose_name='请求头')
    params = models.JSONField(default=dict, blank=True, verbose_name='查询参数')
    body = models.TextField(blank=True, null=True, verbose_name='请求体')
    body_type = models.CharField(max_length=20, choices=[('form', '表单'), ('json', 'JSON'), ('text', '文本')], default='json', verbose_name='请求体类型')
    timeout = models.IntegerField(default=30, verbose_name='超时时间(秒)')
    is_active = models.BooleanField(default=True, verbose_name='是否激活')
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, verbose_name='创建人')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    def __str__(self):
        return f"{self.method} {self.url} ({self.name})"

    class Meta:
        verbose_name = 'API测试用例'
        verbose_name_plural = 'API测试用例管理'


# API断言模型
class ApiAssertion(models.Model):
    ASSERTION_TYPE_CHOICES = [
        ('equals', '等于'),
        ('contains', '包含'),
        ('not_equals', '不等于'),
        ('not_contains', '不包含'),
        ('greater_than', '大于'),
        ('less_than', '小于'),
        ('greater_than_or_equal', '大于等于'),
        ('less_than_or_equal', '小于等于'),
        ('regex', '正则匹配'),
        ('json_path', 'JSON路径匹配'),
        ('status_code', '状态码'),
    ]

    test_case = models.ForeignKey(ApiTestCase, on_delete=models.CASCADE, related_name='assertions', verbose_name='所属测试用例')
    assertion_type = models.CharField(max_length=30, choices=ASSERTION_TYPE_CHOICES, verbose_name='断言类型')
    field = models.CharField(max_length=200, blank=True, null=True, verbose_name='字段路径')
    expected_value = models.TextField(verbose_name='期望值')
    description = models.TextField(blank=True, null=True, verbose_name='断言描述')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    def __str__(self):
        return f"{self.assertion_type}: {self.field} = {self.expected_value}"

    class Meta:
        verbose_name = 'API断言'
        verbose_name_plural = 'API断言管理'


# API测试结果模型
class ApiTestResult(models.Model):
    STATUS_CHOICES = [
        ('pass', '通过'),
        ('fail', '失败'),
        ('error', '错误'),
        ('skipped', '跳过'),
    ]

    test_case = models.ForeignKey(ApiTestCase, on_delete=models.CASCADE, related_name='results', verbose_name='测试用例')
    environment = models.ForeignKey(ApiEnvironment, on_delete=models.SET_NULL, null=True, verbose_name='测试环境')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, verbose_name='测试状态')
    response_status_code = models.IntegerField(null=True, blank=True, verbose_name='响应状态码')
    response_time = models.FloatField(null=True, blank=True, verbose_name='响应时间(毫秒)')
    response_headers = models.JSONField(default=dict, blank=True, verbose_name='响应头')
    response_body = models.TextField(blank=True, null=True, verbose_name='响应体')
    error_message = models.TextField(blank=True, null=True, verbose_name='错误信息')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='执行时间')

    def __str__(self):
        return f"{self.test_case.name} - {self.status} ({self.created_at.strftime('%Y-%m-%d %H:%M:%S')})"

    class Meta:
        verbose_name = 'API测试结果'
        verbose_name_plural = 'API测试结果管理'
        ordering = ['-created_at']