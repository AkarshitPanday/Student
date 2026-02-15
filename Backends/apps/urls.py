from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AppViewSet

router = DefaultRouter()
router.register('students', AppViewSet, basename='students')

urlpatterns = [
    path('', include(router.urls)),
]