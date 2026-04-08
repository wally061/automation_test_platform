from django.db import models

# APP测试模块模型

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
    udid = models.CharField(max_length=100, unique=True, verbose_name='设备唯一标识')
    device_type = models.CharField(max_length=20, choices=DEVICE_TYPE_CHOICES, verbose_name='设备类型')
    os_version = models.CharField(max_length=20, verbose_name='系统版本')
    manufacturer = models.CharField(max_length=50, verbose_name='制造商')
    model = models.CharField(max_length=50, verbose_name='设备型号')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='offline', verbose_name='设备状态')
    ip_address = models.CharField(max_length=50, blank=True, null=True, verbose_name='IP地址')
    battery_level = models.IntegerField(blank=True, null=True, verbose_name='电池电量')
    is_available = models.BooleanField(default=True, verbose_name='是否可用')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    class Meta:
        verbose_name = '移动设备'
        verbose_name_plural = '移动设备'
        ordering = ['-created_at']
    
    def __str__(self):
        return f'{self.name} ({self.udid})'

# APP应用信息模型
class AppInfo(models.Model):
    APP_TYPE_CHOICES = [
        ('native', '原生应用'),
        ('web', 'Web应用'),
        ('hybrid', '混合应用'),
    ]
    
    name = models.CharField(max_length=100, verbose_name='应用名称')
    package_name = models.CharField(max_length=200, verbose_name='应用包名')
    app_type = models.CharField(max_length=20, choices=APP_TYPE_CHOICES, verbose_name='应用类型')
    version = models.CharField(max_length=50, verbose_name='版本号')
    build_number = models.CharField(max_length=50, blank=True, null=True, verbose_name='构建号')
    file_path = models.CharField(max_length=500, blank=True, null=True, verbose_name='应用文件路径')
    description = models.TextField(blank=True, null=True, verbose_name='应用描述')
    is_active = models.BooleanField(default=True, verbose_name='是否激活')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    class Meta:
        verbose_name = 'APP应用信息'
        verbose_name_plural = 'APP应用信息'
        ordering = ['-created_at']
    
    def __str__(self):
        return f'{self.name} ({self.package_name}) - v{self.version}'

# APP测试用例模型
class AppTestCase(models.Model):
    TEST_TYPE_CHOICES = [
        ('ui', 'UI测试'),
        ('api', 'API测试'),
        ('performance', '性能测试'),
    ]
    
    name = models.CharField(max_length=200, verbose_name='测试用例名称')
    description = models.TextField(blank=True, null=True, verbose_name='测试用例描述')
    app = models.ForeignKey(AppInfo, on_delete=models.CASCADE, related_name='test_cases', verbose_name='关联应用')
    test_type = models.CharField(max_length=20, choices=TEST_TYPE_CHOICES, default='ui', verbose_name='测试类型')
    test_steps = models.TextField(verbose_name='测试步骤')
    expected_result = models.TextField(verbose_name='预期结果')
    actual_result = models.TextField(blank=True, null=True, verbose_name='实际结果')
    status = models.CharField(max_length=20, choices=[('pass', '通过'), ('fail', '失败'), ('pending', '待执行')], default='pending', verbose_name='测试状态')
    is_active = models.BooleanField(default=True, verbose_name='是否激活')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    class Meta:
        verbose_name = 'APP测试用例'
        verbose_name_plural = 'APP测试用例'
        ordering = ['-created_at']
    
    def __str__(self):
        return f'{self.name} ({self.app.name})'

# APP测试集模型
class AppTestSuite(models.Model):
    name = models.CharField(max_length=200, verbose_name='测试集名称')
    description = models.TextField(blank=True, null=True, verbose_name='测试集描述')
    app = models.ForeignKey(AppInfo, on_delete=models.CASCADE, related_name='test_suites', verbose_name='关联应用')
    test_cases = models.ManyToManyField(AppTestCase, related_name='test_suites', verbose_name='包含测试用例')
    status = models.CharField(max_length=20, choices=[('pass', '通过'), ('fail', '失败'), ('pending', '待执行')], default='pending', verbose_name='测试状态')
    is_active = models.BooleanField(default=True, verbose_name='是否激活')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    class Meta:
        verbose_name = 'APP测试集'
        verbose_name_plural = 'APP测试集'
        ordering = ['-created_at']
    
    def __str__(self):
        return f'{self.name} ({self.app.name})'
