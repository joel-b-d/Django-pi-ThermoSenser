from rest_framework import serializers
from .models import sensor_model

class serial_convert(serializers.ModelSerializer):
    class Meta:
        model= sensor_model
        fields = '__all__'
