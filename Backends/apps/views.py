from django.shortcuts import render
from rest_framework import viewsets
from apps.models import Apps
from apps.serializers import AppsSerializer

# Create your views here.

class AppViewSet(viewsets.ModelViewSet):
    queryset = Apps.objects.all()
    serializer_class = AppsSerializer
 