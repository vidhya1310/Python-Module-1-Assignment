from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import SlotViewSet, BookingViewSet, SummaryAPIView

router = DefaultRouter()
router.register("slots", SlotViewSet, basename="slot")
router.register("bookings", BookingViewSet, basename="booking")

urlpatterns = [
    path("summary/", SummaryAPIView.as_view(), name="summary"),
    path("", include(router.urls)),
]
