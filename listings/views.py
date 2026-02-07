from .models import Listing
from rest_framework import viewsets
from .serializers import ListingSerializer


# Create your views here.

#  Listing ViewSet for CRUD operations
class ListingViewSet(viewsets.ModelViewSet):
    queryset = Listing.objects.all()
    serializer_class = ListingSerializer
    
    # Optionally, you can override methods for custom behavior
    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Filtering based on query parameters (if any)
        user_id = self.request.query_params.get('user_id')
        region_id = self.request.query_params.get('region_id')
        
        # Apply filters if parameters are provided
        if user_id is not None:
            queryset = queryset.filter(user__id=user_id)
        
        if region_id is not None:
            queryset =queryset.filter(region__id=region_id)
        
        return queryset
    
    # Optional: Override create, update, destroy methods if needed
    def perform_create(self, serializer):
        serializer.save()
        
    def perform_update(self, serializer):
        serializer.save()
        
    def perform_destroy(self, instance):
        instance.delete()
        
                