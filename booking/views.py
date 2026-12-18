from rest_framework import status , mixins , generics
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny , IsAuthenticated
from rest_framework.viewsets import ModelViewSet , ReadOnlyModelViewSet
from rest_framework.exceptions import MethodNotAllowed
from rest_framework.decorators import action

from django.shortcuts import get_object_or_404

from booking.models import (
                            ServiceOffering ,
                            ProviderProfile,
                            AvailabilitySlot
)
from booking.serializers import (
                                 ServiceOfferingSerializers ,
                                 ServiceDetailSerializers ,
                                 ProviderDetailSerializers,
                                 ProviderProfileSerializers,
                                 AvailabilitySlotSerializers
)

class HealthCheckAPIView(APIView):
    
    permission_classes = [AllowAny]
    
    
    def get(self , request):
        
        return Response(
            {
                "status" : "ok" , 
                "service": "smart booking"
            }
        )
class ServiceOfferingViewSet(ModelViewSet):
    
    # queryset = ServiceOffering.objects.filter(
    #     is_active = True
    # )
    
    # serializer_class = ServiceOfferingSerializers
    
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        
        queryset = ServiceOffering.objects.all()
        
        if self.action in ["list" , "retrieve"]:
            return queryset
        
        return queryset.filter(is_active = True)
    
    
    def get_serializer_class(self):
        print("Current action:", self.action)
        if self.action == "retrieve":
            return ServiceDetailSerializers
        
        
        return ServiceOfferingSerializers
    
    def perform_create(self , serializer):
        print("Creating service...")
        provider = serializer.validated_data.get("provider")
        
        print("provider: " , provider)
        print("provider type:" ,type(provider))
        serializer.save()
        
    def destroy(self , request , *args , **kwargs):
        raise MethodNotAllowed("DELETE")
    
    @action(
        detail=True,
        methods=["post"],
        url_path="deactivate"
        )
    def deactivate(self , request , pk = None):
        service = self.get_object()
        
        service.is_active = False
        service.save(update_field = ["is_active"]) 
        
        return Response(
            {"message" : "Service deactivated."} ,
        status= status.HTTP_200_OK
        )
        
    @action(
        detail=True,
        methods=["post"],
        url_path="activate"
        )
    def activate(self , request , pk= None):
        service = self.get_object()
        
        service.is_active = True
        service.save(update_field = ['is_active'])
        
        return Response(
            {"message" : "Service activated successfully"},
            status = status.HTTP_200_OK
        )
        
    @action(
        detail=False,
        methods=["get"],
        url_path= "active-count"
    )
    def active_count(self , request):
        count = ServiceOffering.objects.filter(is_active = True).count()
        
        return Response({
            "active_services" : count
        })
class ProviderViewSet(ReadOnlyModelViewSet):
    permission_classes = [AllowAny]
    
    queryset = ProviderProfile.objects.all()
    
    def get_queryset(self):
        return ProviderProfile.objects.select_related(
            "user"
        ).prefetch_related(
            "services"
        )
        
    def get_serializer_class(self):
        if self.action == "retrieve":
            return ProviderDetailSerializers
        
        return ProviderProfileSerializers   
class AvailabilitySlotViewSet(ModelViewSet):
    
    permission_classes = [AllowAny]
    serializer_class = AvailabilitySlotSerializers
    
    queryset = AvailabilitySlot.objects.all()
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        provider_id = self.request.query_params.get("provider_id")
        
        if provider_id is not None:
            if not provider_id.isdigit():
                
                return queryset.none()
            
            queryset = queryset.filter(provider_id = provider_id)
        
        return queryset
     
class WhoAmIAPIView(APIView):
    
    permission_classes = [IsAuthenticated]
    
    def get(self , request):
        return Response({
            "id" : request.user.id,
            "username" : request.user.get_username(),
            "is_authenticated" : request.user.is_authenticated,
            "authentication_type" : (
                type(request.successful_authenticator).__name__    # get type and give name
            ),
        })
    
    
     
# ================================= old =================================

'''

class ServiceListApiView(
    mixins.ListModelMixin ,
    mixins.CreateModelMixin,
    generics.GenericAPIView
):
    serializer_class = ServiceOfferingSerializers
    permission_classes = [AllowAny]
    
    def get_queryset(self):
        return ServiceOffering.objects.filter(is_active = True).order_by("id")
    
    def get(self , request , *args , **kwargs) :
        
        return self.list(request , *args , **kwargs)
    
    def post(self , request , *args , **kwargs):
        
        return self.create(request , *args , **kwargs) 
class ServiceListV2ApiView(
    generics.ListCreateAPIView
) :
    serializer_class = ServiceOfferingSerializers
    permission_classes = [AllowAny]
    
    def get_queryset(self):
        
        return ServiceOffering.objects.filter(is_active = True).order_by("id")
class ServiceDetailAPIView(APIView):
    
    permission_classes = [AllowAny]
    
    def get_object(self , pk):
        return get_object_or_404(
            ServiceOffering ,
            pk = pk,
            is_active = True,
        )
    
    def get(self , request , pk):
        
        services = self.get_object(pk)
        
        serializer = ServiceOfferingSerializers(services)
        
        return Response(serializer.data)
    
    def put(self , request , pk):
        
        service = self.get_object(pk)
        
        serializer = ServiceOfferingSerializers(
            service ,
            data = request.data,
        )
        
        serializer.is_valid(raise_exception=True)
        serializer.save()
        
        return Response(serializer.data)
    
    def patch(self , request , pk):
        service = self.get_object(pk)
        
        serializer = ServiceOfferingSerializers(
            service ,
            data = request.data,
            partial = True,
        )
        
        serializer.is_valid(raise_exception=True)
        serializer.save()
        
        return Response(serializer.data)
class ServiceDetailV2APIView(generics.RetrieveUpdateAPIView):
    
    queryset = ServiceOffering.objects.filter(
        is_active = True
    )
    
    serializer_class = ServiceOfferingSerializers
    permission_classes = [AllowAny]
    
    # def get_object(self):
        
    #     print("URL kwargs:" , self.kwargs)
    #     print("Lookup field:" , self.lookup_field)
    #     print("Lookup URL kwargs:" , self.lookup_url_kwarg)
        
    #     obj = super().get_object()
        
    #     print("URL kwargs:" , obj.pk , obj.title)
    #     return obj

'''       
        