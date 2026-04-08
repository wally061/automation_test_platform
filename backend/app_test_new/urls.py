from rest_framework.routers import DefaultRouter
from .views import MobileDeviceViewSet, AppInfoViewSet, AppTestCaseViewSet, AppTestSuiteViewSet

router = DefaultRouter()
router.register(r'devices', MobileDeviceViewSet, basename='app-test-device')
router.register(r'apps', AppInfoViewSet, basename='app-test-app')
router.register(r'test-cases', AppTestCaseViewSet, basename='app-test-case')
router.register(r'test-suites', AppTestSuiteViewSet, basename='app-test-suite')

urlpatterns = router.urls
