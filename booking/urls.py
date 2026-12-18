from django.urls import path

from rest_framework.routers import DefaultRouter

from booking.views import (
    ServiceOfferingViewSet,
    ProviderViewSet,
    AvailabilitySlotViewSet,
    WhoAmIAPIView,
    HealthCheckAPIView
    )

router = DefaultRouter()

router.register(
    r"services" ,
    ServiceOfferingViewSet,
    basename="service"
)

router.register(
    r"providers",
    ProviderViewSet,
    basename="provider"
)

router.register(
    r"slots",
    AvailabilitySlotViewSet,
    basename="slot"
)

urlpatterns = [
    path("health/" , HealthCheckAPIView.as_view() , name = "api-health" ) ,
    path("whoami/" , WhoAmIAPIView.as_view() , name = "api-whoami"),
    
] + router.urls


# path("services/" , ServiceListApiView.as_view() , name = "service-list"),
#     path("services2/" , ServiceListV2ApiView.as_view() , name = "service-list2"),
#     path("services/<int:pk>/" , ServiceDetailAPIView.as_view() , name = "service-detail"),
#     path("services2/<int:pk>/" , ServiceDetailV2APIView.as_view() , name = "service-detail2"),
#     path("services-test/" , ServiceOfferingViewSet.as_view({
#             "get" : "list",
#             "post" : "create"
#     }) , name = "service-test"),path("services/" , ServiceListApiView.as_view() , name = "service-list"),
#     path("services2/" , ServiceListV2ApiView.as_view() , name = "service-list2"),
#     path("services/<int:pk>/" , ServiceDetailAPIView.as_view() , name = "service-detail"),
#     path("services2/<int:pk>/" , ServiceDetailV2APIView.as_view() , name = "service-detail2"),
#     path("services-test/" , ServiceOfferingViewSet.as_view({
#             "get" : "list",
#             "post" : "create"
#     }) , name = "service-test"),