from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    WebTestSuiteViewSet,
    WebTestCaseViewSet,
    WebElementViewSet,
    WebTestStepViewSet,
    WebScriptViewSet,
    WebTestResultViewSet
)

router = DefaultRouter()
router.register(r'suites', WebTestSuiteViewSet, basename='web-test-suite')
router.register(r'test-cases', WebTestCaseViewSet, basename='web-test-case')
router.register(r'elements', WebElementViewSet, basename='web-element')
router.register(r'steps', WebTestStepViewSet, basename='web-test-step')
router.register(r'scripts', WebScriptViewSet, basename='web-script')
router.register(r'results', WebTestResultViewSet, basename='web-test-result')

urlpatterns = [
    path('', include(router.urls)),
]
