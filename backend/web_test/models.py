from django.db import models
from django.contrib.auth.models import User


# Web测试套件模型
class WebTestSuite(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name='测试套件名称')
    description = models.TextField(blank=True, null=True, verbose_name='测试套件描述')
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, verbose_name='创建人')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Web测试套件'
        verbose_name_plural = 'Web测试套件管理'


# Web测试用例模型
class WebTestCase(models.Model):
    STATUS_CHOICES = [
        ('active', '激活'),
        ('inactive', '停用'),
    ]

    name = models.CharField(max_length=100, verbose_name='测试用例名称')
    description = models.TextField(blank=True, null=True, verbose_name='测试用例描述')
    suite = models.ForeignKey(WebTestSuite, on_delete=models.SET_NULL, null=True, blank=True, related_name='test_cases', verbose_name='所属测试套件')
    url = models.URLField(max_length=200, verbose_name='测试页面URL')
    browser = models.CharField(max_length=20, choices=[('chrome', 'Chrome'), ('firefox', 'Firefox'), ('edge', 'Edge'), ('safari', 'Safari')], default='chrome', verbose_name='浏览器')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='active', verbose_name='状态')
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, verbose_name='创建人')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Web测试用例'
        verbose_name_plural = 'Web测试用例管理'


# 页面元素模型
class WebElement(models.Model):
    LOCATOR_TYPE_CHOICES = [
        ('id', 'ID'),
        ('name', 'Name'),
        ('class_name', 'Class Name'),
        ('xpath', 'XPath'),
        ('css_selector', 'CSS Selector'),
        ('link_text', 'Link Text'),
        ('partial_link_text', 'Partial Link Text'),
        ('tag_name', 'Tag Name'),
    ]

    test_case = models.ForeignKey(WebTestCase, on_delete=models.CASCADE, related_name='elements', verbose_name='所属测试用例')
    name = models.CharField(max_length=100, verbose_name='元素名称')
    locator_type = models.CharField(max_length=20, choices=LOCATOR_TYPE_CHOICES, verbose_name='定位方式')
    locator_value = models.CharField(max_length=200, verbose_name='定位值')
    description = models.TextField(blank=True, null=True, verbose_name='元素描述')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    def __str__(self):
        return f"{self.name} ({self.locator_type}: {self.locator_value})"

    class Meta:
        verbose_name = '页面元素'
        verbose_name_plural = '页面元素管理'


# Web测试步骤模型
class WebTestStep(models.Model):
    ACTION_TYPE_CHOICES = [
        ('open', '打开页面'),
        ('click', '点击'),
        ('send_keys', '输入文本'),
        ('clear', '清空文本'),
        ('select', '选择'),
        ('wait', '等待'),
        ('assert', '断言'),
        ('switch_window', '切换窗口'),
        ('switch_frame', '切换框架'),
        ('back', '返回'),
        ('forward', '前进'),
        ('refresh', '刷新'),
        ('close', '关闭页面'),
    ]

    test_case = models.ForeignKey(WebTestCase, on_delete=models.CASCADE, related_name='steps', verbose_name='所属测试用例')
    step_order = models.IntegerField(verbose_name='步骤顺序')
    action_type = models.CharField(max_length=20, choices=ACTION_TYPE_CHOICES, verbose_name='操作类型')
    element = models.ForeignKey(WebElement, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='操作元素')
    input_value = models.CharField(max_length=200, blank=True, null=True, verbose_name='输入值')
    wait_time = models.IntegerField(default=0, verbose_name='等待时间(秒)')
    description = models.TextField(blank=True, null=True, verbose_name='步骤描述')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    def __str__(self):
        return f"Step {self.step_order}: {self.action_type}"

    class Meta:
        verbose_name = '测试步骤'
        verbose_name_plural = '测试步骤管理'
        ordering = ['test_case', 'step_order']


# Web测试脚本模型
class WebScript(models.Model):
    SCRIPT_TYPE_CHOICES = [
        ('recorded', '录制生成'),
        ('manual', '手动编写'),
    ]

    test_case = models.OneToOneField(WebTestCase, on_delete=models.CASCADE, related_name='script', verbose_name='所属测试用例')
    script_type = models.CharField(max_length=20, choices=SCRIPT_TYPE_CHOICES, default='recorded', verbose_name='脚本类型')
    content = models.TextField(verbose_name='脚本内容')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    def __str__(self):
        return f"Script for {self.test_case.name}"

    class Meta:
        verbose_name = '测试脚本'
        verbose_name_plural = '测试脚本管理'


# Web测试结果模型
class WebTestResult(models.Model):
    STATUS_CHOICES = [
        ('pass', '通过'),
        ('fail', '失败'),
        ('error', '错误'),
        ('skipped', '跳过'),
    ]

    test_case = models.ForeignKey(WebTestCase, on_delete=models.CASCADE, related_name='results', verbose_name='测试用例')
    browser = models.CharField(max_length=20, verbose_name='测试浏览器')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, verbose_name='测试状态')
    start_time = models.DateTimeField(verbose_name='开始时间')
    end_time = models.DateTimeField(verbose_name='结束时间')
    duration = models.FloatField(verbose_name='执行时长(秒)')
    error_message = models.TextField(blank=True, null=True, verbose_name='错误信息')
    screenshot_path = models.CharField(max_length=200, blank=True, null=True, verbose_name='截图路径')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')

    def __str__(self):
        return f"{self.test_case.name} - {self.status} ({self.start_time.strftime('%Y-%m-%d %H:%M:%S')})"

    class Meta:
        verbose_name = 'Web测试结果'
        verbose_name_plural = 'Web测试结果管理'
        ordering = ['-created_at']