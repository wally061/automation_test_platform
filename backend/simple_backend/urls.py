from django.contrib import admin
from django.urls import path
from django.http import JsonResponse

# 简单的测试视图
def test_view(request):
    return JsonResponse({'message': '测试成功', 'status': 'ok'})

def devices_view(request):
    return JsonResponse({'devices': [], 'message': '设备列表', 'status': 'success'})

urlpatterns = [
    path('admin/', admin.site.urls),
    path('test/', test_view, name='test'),
    path('api/app-test/devices/', devices_view, name='devices'),
]
