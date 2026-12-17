from django.db.models import Count, Sum
from rest_framework import viewsets, filters
from rest_framework.permissions import IsAdminUser
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Slot, Booking
from .serializers import SlotSerializer, BookingSerializer
from .permissions import SlotAccessPermission, BookingAccessPermission


class SlotViewSet(viewsets.ModelViewSet):
    serializer_class = SlotSerializer
    permission_classes = [SlotAccessPermission]
    filter_backends = [filters.OrderingFilter]
    ordering_fields = ["seats", "date"]
    ordering = ["date", "id"]

    def get_queryset(self):
        queryset = Slot.objects.all().order_by("date", "id")
        slot_type = self.request.query_params.get("type")
        if slot_type:
            queryset = queryset.filter(type=slot_type)
        return queryset


class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.select_related("slot").all()
    serializer_class = BookingSerializer
    permission_classes = [BookingAccessPermission]


class SummaryAPIView(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request):
        booked = Booking.objects.filter(status=Booking.STATUS_BOOKED)
        total = booked.aggregate(total=Sum("amount"))["total"] or 0
        by_type = []
        for slot_type in (1, 2, 3):
            rows = booked.filter(slot__type=slot_type)
            data = rows.aggregate(bookings=Count("id"), revenue=Sum("amount"))
            by_type.append({
                "type": slot_type,
                "bookings": data["bookings"] or 0,
                "revenue": data["revenue"] or 0,
            })
        return Response({"total": total, "by_type": by_type})
