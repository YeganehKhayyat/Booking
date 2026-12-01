from django.urls import path

from booking.views import (
    HealthCheckAPIView,
    ServiceListApiView ,
    ServiceDetailAPIView , 
    ServiceListV2ApiView , 
    ServiceDetailV2APIView
    )

urlpatterns = [
    path("health/" , HealthCheckAPIView.as_view() , name = "api-health" ) ,
    path("services/" , ServiceListApiView.as_view() , name = "service-list"),
    path("services2/" , ServiceListV2ApiView.as_view() , name = "service-list2"),
    path("services/<int:pk>/" , ServiceDetailAPIView.as_view() , name = "service-detail"),
    path("services2/<int:pk>/" , ServiceDetailV2APIView.as_view() , name = "service-detail2"),
]