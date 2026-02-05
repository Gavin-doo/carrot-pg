from .models import Region
from .serializers import RegionSerializer
from rest_framework import generics

# Create your views here.
class RegionListCreateView(generics.ListCreateAPIView):
    queryset = Region.objects.all()
    serializer_class = RegionSerializer

class RegionRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Region.objects.all()
    serializer_class = RegionSerializer
    lookup_field = 'id'

    def get_object(self):
        return generics.get_object_or_404(self.get_queryset(), id=self.kwargs['id'])
    
class RegionNameListView(generics.ListAPIView):
    queryset = Region.objects.all()
    serializer_class = RegionSerializer

    def get_queryset(self):
        return self.queryset.only('name')
