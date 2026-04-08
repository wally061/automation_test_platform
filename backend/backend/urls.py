"""
URL configuration for backend project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse

# 简单的测试视图函数
def simple_test_view(request):
    return JsonResponse({'message': '测试成功', 'app': 'app_test'})

# 移动设备测试视图
def device_test_view(request):
    return JsonResponse({'message': '设备测试视图', 'status': 'success'})

# 直接返回设备列表的简单视图
def devices_list_view(request):
    return JsonResponse({'devices': [], 'message': '设备列表'})

urlpatterns = [
    path('admin/', admin.site.urls),
    path('test/', lambda request: JsonResponse({'message': '根路径测试成功'})),  # 根路径测试路由
    path('api/users/', include('user_management.urls')),
    path('api/api-test/', include('api_test.urls')),
    path('api/web-test/', include('web_test.urls')),
    path('api/app-test/', include('app_test_new.urls')),  # 包含app_test_new应用的路由
    path('api/test/', simple_test_view, name='simple-test'),  # 简单测试路由
]
