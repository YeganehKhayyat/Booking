from datetime import timedelta
from django.utils import timezone
from django.test import TestCase
from rest_framework.exceptions import ValidationError
from booking.serializers import AvailabilitySlotSerializers

class AvailabilitySlotValidationTest(TestCase):
    
    def test_start_at_in_the_past(self):
        
        past_time = timezone.now() - timedelta(days=1)
        future_end = timezone.now() + timedelta(days=1)
        
        data = {
            "start_at": past_time,
            "end_at": future_end,
            "is_active": True
        }
        
        serializer = AvailabilitySlotSerializers(data=data)
        
        self.assertFalse(serializer.is_valid())
        
        self.assertIn("start_at", serializer.errors)

    def test_start_at_in_the_future(self):
        
        future_start = timezone.now() + timedelta(hours=1)
        future_end = timezone.now() + timedelta(hours=2)
        
        data = {
            "start_at": future_start,
            "end_at": future_end,
            "is_active": True
        }
        
        serializer = AvailabilitySlotSerializers(data=data)
        self.assertTrue(serializer.is_valid())
