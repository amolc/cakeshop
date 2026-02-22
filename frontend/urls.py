from django.urls import path
from .views import HomeView, CartView, CheckoutView, OrderSuccessView, add_to_cart, remove_from_cart, update_cart_item

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('cart/', CartView.as_view(), name='cart'),
    path('checkout/', CheckoutView.as_view(), name='checkout'),
    path('order-success/', OrderSuccessView.as_view(), name='order_success'),
    path('cart/add/<int:product_id>/', add_to_cart, name='add_to_cart'),
    path('cart/remove/<int:item_id>/', remove_from_cart, name='remove_from_cart'),
    path('cart/update/<int:item_id>/', update_cart_item, name='update_cart_item'),
]
