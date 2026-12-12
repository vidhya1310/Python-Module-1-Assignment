# myapp/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path("api/menu/<int:restaurant_id>/", views.restaurant_menu_api, name="restaurant_menu_api"),
]


# DSectionD/urls.py
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("myapp.urls")),
]
