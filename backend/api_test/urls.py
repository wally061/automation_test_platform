from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    ApiEnvironmentViewSet,
    ApiTestSuiteViewSet,
    ApiTestCaseViewSet,
    ApiAssertionViewSet,
    ApiTestResultViewSet
)

router = DefaultRouter()
router.register(r'environments', ApiEnvironmentViewSet)
router.register(r'suites', ApiTestSuiteViewSet)
router.register(r'testcases', ApiTestCaseViewSet)
router.register(r'assertions', ApiAssertionViewSet)
router.register(r'results', ApiTestResultViewSet)

urlpatterns = [
    path('', include(router.urls)),
]