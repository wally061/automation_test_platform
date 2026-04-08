from rest_framework.routers import DefaultRouter
from .views import (
    MobileDeviceViewSet,
    AppTestSuiteViewSet,
    AppInfoViewSet,
    AppTestCaseViewSet,
    AppElementViewSet,
    AppTestStepViewSet,
    AppScriptViewSet,
    AppTestResultViewSet
)

router = DefaultRouter()
router.register(r'devices', MobileDeviceViewSet, basename='app-test-device')
router.register(r'suites', AppTestSuiteViewSet, basename='app-test-suite')
router.register(r'apps', AppInfoViewSet, basename='app-test-app')
router.register(r'test-cases', AppTestCaseViewSet, basename='app-test-case')
router.register(r'elements', AppElementViewSet, basename='app-test-element')
router.register(r'steps', AppTestStepViewSet, basename='app-test-step')
router.register(r'scripts', AppScriptViewSet, basename='app-test-script')
router.register(r'results', AppTestResultViewSet, basename='app-test-result')

urlpatterns = router.urls
