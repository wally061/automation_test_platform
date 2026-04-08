from django.db import models
from django.contrib.auth.models import User


# 移动设备模型
class MobileDevice(models.Model):
    DEVICE_TYPE_CHOICES = [
        ('android', 'Android'),
        ('ios', 'iOS'),
    ]
    
    STATUS_CHOICES = [
        ('online', '在线'),
        ('offline', '离线'),
        ('busy', '繁忙'),
        ('maintenance', '维护中'),
    ]
    
    name = models.CharField(max_length=100, verbose_name='设备名称')
    device_type = models.CharField(max_length=20, choices=DEVICE_TYPE_CHOICES, verbose_name='设备类型')
    udid = models.CharField(max_length=100, unique=True, verbose_name='设备唯一标识')
    os_version = models.CharField(max_length=20, verbose_name='系统版本')
    model = models.CharField(max_length=100, verbose_name='设备型号')
    manufacturer = models.CharField(max_length=100, verbose_name='设备厂商')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='offline', verbose_name='设备状态')
    ip_address = models.CharField(max_length=50, blank=True, null=True, verbose_name='IP地址')
    port = models.IntegerField(blank=True, null=True, verbose_name='端口')
    description = models.TextField(blank=True, null=True, verbose_name='设备描述')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    def __str__(self):
        return f"{self.name} ({self.udid})"
    
    class Meta:
        verbose_name = '移动设备'
        verbose_name_plural = '移动设备管理'


# APP测试套件模型
class AppTestSuite(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name='测试套件名称')
    description = models.TextField(blank=True, null=True, verbose_name='测试套件描述')
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, verbose_name='创建人')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'APP测试套件'
        verbose_name_plural = 'APP测试套件管理'


# APP应用信息模型
class AppInfo(models.Model):
    PLATFORM_CHOICES = [
        ('android', 'Android'),
        ('ios', 'iOS'),
    ]
    
    name = models.CharField(max_length=100, verbose_name='应用名称')
    package_name = models.CharField(max_length=200, verbose_name='包名/ Bundle ID')
    platform = models.CharField(max_length=20, choices=PLATFORM_CHOICES, verbose_name='平台')
    version = models.CharField(max_length=20, verbose_name='应用版本')
    path = models.CharField(max_length=200, verbose_name='应用路径')
    description = models.TextField(blank=True, null=True, verbose_name='应用描述')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    def __str__(self):
        return f"{self.name} ({self.package_name})"
    
    class Meta:
        verbose_name = 'APP应用信息'
        verbose_name_plural = 'APP应用信息管理'


# APP测试用例模型
class AppTestCase(models.Model):
    STATUS_CHOICES = [
        ('active', '激活'),
        ('inactive', '停用'),
    ]
    
    name = models.CharField(max_length=100, verbose_name='测试用例名称')
    description = models.TextField(blank=True, null=True, verbose_name='测试用例描述')
    suite = models.ForeignKey(AppTestSuite, on_delete=models.SET_NULL, null=True, blank=True, related_name='test_cases', verbose_name='所属测试套件')
    app = models.ForeignKey(AppInfo, on_delete=models.SET_NULL, null=True, verbose_name='测试应用')
    device = models.ForeignKey(MobileDevice, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='测试设备')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='active', verbose_name='状态')
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, verbose_name='创建人')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'APP测试用例'
        verbose_name_plural = 'APP测试用例管理'


# APP页面元素模型
class AppElement(models.Model):
    LOCATOR_TYPE_CHOICES = [
        ('id', 'ID'),
        ('name', 'Name'),
        ('xpath', 'XPath'),
        ('css_selector', 'CSS Selector'),
        ('accessibility_id', 'Accessibility ID'),
        ('class_name', 'Class Name'),
        ('android_uiautomator', 'Android UiAutomator'),
        ('ios_predicate', 'iOS Predicate'),
        ('ios_class_chain', 'iOS Class Chain'),
    ]
    
    test_case = models.ForeignKey(AppTestCase, on_delete=models.CASCADE, related_name='elements', verbose_name='所属测试用例')
    name = models.CharField(max_length=100, verbose_name='元素名称')
    locator_type = models.CharField(max_length=30, choices=LOCATOR_TYPE_CHOICES, verbose_name='定位方式')
    locator_value = models.CharField(max_length=200, verbose_name='定位值')
    description = models.TextField(blank=True, null=True, verbose_name='元素描述')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    def __str__(self):
        return f"{self.name} ({self.locator_type}: {self.locator_value})"
    
    class Meta:
        verbose_name = 'APP页面元素'
        verbose_name_plural = 'APP页面元素管理'


# APP测试步骤模型
class AppTestStep(models.Model):
    ACTION_TYPE_CHOICES = [
        ('open_app', '打开应用'),
        ('close_app', '关闭应用'),
        ('click', '点击'),
        ('send_keys', '输入文本'),
        ('clear', '清空文本'),
        ('swipe', '滑动'),
        ('tap', '轻触'),
        ('long_press', '长按'),
        ('wait', '等待'),
        ('assert', '断言'),
        ('switch_context', '切换上下文'),
        ('scroll_to', '滚动到元素'),
        ('take_screenshot', '截图'),
    ]
    
    test_case = models.ForeignKey(AppTestCase, on_delete=models.CASCADE, related_name='steps', verbose_name='所属测试用例')
    step_order = models.IntegerField(verbose_name='步骤顺序')
    action_type = models.CharField(max_length=20, choices=ACTION_TYPE_CHOICES, verbose_name='操作类型')
    element = models.ForeignKey(AppElement, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='操作元素')
    input_value = models.CharField(max_length=200, blank=True, null=True, verbose_name='输入值')
    wait_time = models.IntegerField(default=0, verbose_name='等待时间(秒)')
    description = models.TextField(blank=True, null=True, verbose_name='步骤描述')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    def __str__(self):
        return f"Step {self.step_order}: {self.action_type}"
    
    class Meta:
        verbose_name = 'APP测试步骤'
        verbose_name_plural = 'APP测试步骤管理'
        ordering = ['test_case', 'step_order']


# APP测试脚本模型
class AppScript(models.Model):
    SCRIPT_TYPE_CHOICES = [
        ('recorded', '录制生成'),
        ('manual', '手动编写'),
    ]
    
    test_case = models.OneToOneField(AppTestCase, on_delete=models.CASCADE, related_name='script', verbose_name='所属测试用例')
    script_type = models.CharField(max_length=20, choices=SCRIPT_TYPE_CHOICES, default='recorded', verbose_name='脚本类型')
    content = models.TextField(verbose_name='脚本内容')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    def __str__(self):
        return f"Script for {self.test_case.name}"
    
    class Meta:
        verbose_name = 'APP测试脚本'
        verbose_name_plural = 'APP测试脚本管理'


# APP测试结果模型
class AppTestResult(models.Model):
    STATUS_CHOICES = [
        ('pass', '通过'),
        ('fail', '失败'),
        ('error', '错误'),
        ('skipped', '跳过'),
    ]
    
    test_case = models.ForeignKey(AppTestCase, on_delete=models.CASCADE, related_name='results', verbose_name='测试用例')
    device = models.ForeignKey(MobileDevice, on_delete=models.SET_NULL, null=True, verbose_name='测试设备')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, verbose_name='测试状态')
    start_time = models.DateTimeField(verbose_name='开始时间')
    end_time = models.DateTimeField(verbose_name='结束时间')
    duration = models.FloatField(verbose_name='执行时长(秒)')
    error_message = models.TextField(blank=True, null=True, verbose_name='错误信息')
    screenshot_path = models.CharField(max_length=200, blank=True, null=True, verbose_name='截图路径')
    log_path = models.CharField(max_length=200, blank=True, null=True, verbose_name='日志路径')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    
    def __str__(self):
        return f"{self.test_case.name} - {self.status} ({self.start_time.strftime('%Y-%m-%d %H:%M:%S')})"
    
    class Meta:
        verbose_name = 'APP测试结果'
        verbose_name_plural = 'APP测试结果管理'
        ordering = ['-created_at']
