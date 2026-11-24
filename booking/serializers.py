from rest_framework import serializers

class ServiceOfferingSerializers(serializers.Serializer):
    
    i = serializers.IntegerField(read_only = True)
    
    title = serializers.CharField()
    description = serializers.CharField()
    
    duration_minutes = serializers.IntegerField()
    price = serializers.IntegerField()
    
    is_active = serializers.BooleanField()
    
