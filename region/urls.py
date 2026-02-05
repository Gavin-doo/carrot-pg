from .views import RegionListCreateView, RegionRetrieveUpdateDestroyView, RegionNameListView
from django.urls import path

urlpatterns = [
    path('regions/', RegionListCreateView.as_view(), name='region-list-create'),
    path('regions/<int:id>/', RegionRetrieveUpdateDestroyView.as_view(), name='region-detail'),
    path('regions/names/', RegionNameListView.as_view(), name='region-name-list'),
]