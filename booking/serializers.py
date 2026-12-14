from rest_framework import serializers

from booking.models import (
    ServiceOffering ,
    ProviderProfile ,
    AvailabilitySlot
    )

class ProviderProfileSerializers(serializers.ModelSerializer):
    username = serializers.CharField(
        source = "user.username" ,
        read_only = True,
    )
    
    class Meta:
        model = ProviderProfile
        fields =[
            "id",
            "username",
            "bio",
            "is_verified",
        ]
class ServiceOfferingSerializers(serializers.ModelSerializer):
    provider = serializers.PrimaryKeyRelatedField(
        queryset = ProviderProfile.objects.all(),
        allow_null = True,
        required = False,
    )
    class Meta:
        model = ServiceOffering
        fields = [
            "id",
            "title",
            "description",
            "duration_minutes",
            "price",
            "is_active",
            "provider"
        ]
        
        read_only_fields = [
            "id" , 
            "is_active"
        ]
    
    def validate_title(self , value):
        
        if(len(value.strip()) < 5):
            raise serializers.ValidationError(
                "Title must have at least 5 char"
            )
            
        return value.strip()
    
    def validate(self , attrs):
        duration = attrs.get("duration_minutes")
        price = attrs.get("price")
        
        if duration is not None and price is not None:
            if duration > 120 and price == 0:
                raise serializers.ValidationError({
                    "price" : (
                        "service longer than 120 minutes cannot be free."
                    )
                })
                
        return attrs
class ServiceDetailSerializers(
    serializers.ModelSerializer
):
    provider = ProviderProfileSerializers(
        read_only = True
    )
    
    class Meta:
        model = ServiceOffering
        fields = [
            "id" , 
            "title",
            "description",
            "duration_minutes" ,
            "is_active",
            "provider",
        ]     
class ServiceSummerySerializers(
    serializers.ModelSerializer
):
    class Meta:
        model = ServiceOffering
        fields = [
            "id",
            "title",
            "duration_minutes",
            "price",
        ]         
class SlotSimpleSerializers(serializers.ModelSerializer):
    class Meta:
        fields = [
            "id",
            "start_at",
            "end_at"
        ]
class ProviderDetailSerializers(
    ProviderProfileSerializers
):
    
    services = ServiceSummerySerializers(
        many = True,
        read_only = True
    )
    
    slots = serializers.SerializerMethodField()
    
    class Meta(ProviderProfileSerializers.Meta):
        fields = (
            ProviderProfileSerializers.Meta.fields + 
            ["services" , "slots"]
        )
    
    def get_slots(self , obj):
        
        active_slots = obj.slots.filter(is_active = True)
        
        return SlotSimpleSerializers(active_slots , many = True).data
class AvailabilitySlotSerializers(serializers.ModelSerializer):
    class Meta:
        model = AvailabilitySlot
        fields = [
            "id",
            "provider",
            "start_at",
            "end_at",
            "is_active",
            
        ]
        read_only_fileds = ["id"]
        
    def validate(self , attrs):
        start = attrs.get(
            getattr(self.instance , "start_at" , None)
        )
        
        end = attrs.get(
            getattr(self.instance , "end_at" , None)
        )        
        
        if start is not None and end is not None:
            if end <= start :
                raise serializers.ValidationError({
                    "end_at" : "End time must be after start time."
                })
                
        return attrs
