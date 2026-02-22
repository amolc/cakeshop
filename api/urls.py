from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CustomerListCreate, CustomerDetail, CategoryViewSet, ProductViewSet

router = DefaultRouter()
router.register(r"categories", CategoryViewSet, basename="category")
router.register(r"products", ProductViewSet, basename="product")

urlpatterns = [
    path("customers/", CustomerListCreate.as_view(), name="customer-list-create"),
    path("customers/<int:pk>/", CustomerDetail.as_view(), name="customer-detail"),
    path("", include(router.urls)),
]
