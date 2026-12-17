from django.urls import path
from . import views

urlpatterns = [
    path('api/slots/', views.slot_api, name='slot_api'),
    path('api/bookings/', views.booking_api, name='booking_api'),
    path('api/daily-collection/', views.daily_collection_api, name='daily_collection_api'),

    path('', views.dashboard, name='dashboard'),
    path('slots/', views.slot_list, name='slot_list'),
    path('create-booking/', views.create_booking, name='create_booking'),
    path('bookings/', views.booking_list, name='booking_list'),
]