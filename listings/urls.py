from django.urls import path
from . import views
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'listings', views.ListingViewSet, basename='listing')
urlpatterns = router.urls

