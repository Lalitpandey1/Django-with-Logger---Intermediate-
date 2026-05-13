from django.urls import path
from .views import (
    ProductCreateView,
    InventoryCreateAPIView,
    InventoryUpdateView
)

urlpatterns = [
    path("products/", ProductCreateView.as_view()),
    path("inventory/", InventoryCreateAPIView.as_view()),
    path("inventory/<int:pk>/", InventoryUpdateView.as_view()),
]