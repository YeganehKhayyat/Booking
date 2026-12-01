from django.urls import path

from booking.views import (
    HealthCheckAPIView,
    ServiceListApiView ,
    ServiceDetailAPIView , 
    ServiceListV2ApiView
    )

urlpatterns = [
    path("health/" , HealthCheckAPIView.as_view() , name = "api-health" ) ,
    path("services/" , ServiceListApiView.as_view() , name = "service-list"),
    path("services/" , ServiceListV2ApiView.as_view() , name = "service-list"),
    path("services/<int:pk>/" , ServiceDetailAPIView.as_view() , name = "service-detail"),
]