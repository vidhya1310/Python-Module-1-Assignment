
from django.contrib import admin
from .models import Restaurant, MenuItem, Order, OrderItem, CustomerProfile


@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'phone', 'is_active')
    search_fields = ('name', 'address')
    list_filter = ('is_active',)


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'restaurant', 'price', 'is_available')
    search_fields = ('name', 'restaurant__name')
    list_filter = ('is_available', 'restaurant')


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'restaurant', 'total_amount', 'order_date')
    search_fields = ('customer__username', 'restaurant__name')
    list_filter = ('order_date', 'restaurant')


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'order', 'menu_item', 'quantity', 'price')
    search_fields = ('menu_item__name', 'order__id')
    list_filter = ('menu_item',)


@admin.register(CustomerProfile)
class CustomerProfileAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'phone')
    search_fields = ('user__username', 'phone')
