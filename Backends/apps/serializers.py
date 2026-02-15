from rest_framework import serializers
from .models import Apps
class AppsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Apps
        fields = '__all__'
        extra_kwargs = {
            'email': {'required': True}
        }