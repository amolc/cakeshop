from django.views.generic import TemplateView
from django.shortcuts import redirect, get_object_or_404
from api.models import Category, Product, Cart, CartItem
import uuid

def _get_cart(request):
    session_id = request.session.get('cart_session_id')
    if not session_id:
        session_id = str(uuid.uuid4())
        request.session['cart_session_id'] = session_id
    
    cart, created = Cart.objects.get_or_create(session_id=session_id, is_active=True)
    return cart

class HomeView(TemplateView):
    template_name = "frontend/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.filter(is_active=True)
        context['featured_products'] = Product.objects.filter(is_active=True).select_related('category').order_by('-created_at')[:8]
        return context

class CartView(TemplateView):
    template_name = "frontend/cart.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['cart'] = _get_cart(self.request)
        return context

class CheckoutView(TemplateView):
    template_name = "frontend/checkout.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['cart'] = _get_cart(self.request)
        return context

    def post(self, request, *args, **kwargs):
        # Process order (mock)
        cart = _get_cart(request)
        # In a real app, we would create an Order object here
        cart.is_active = False 
        cart.save()
        # Clear session to create new cart next time
        if 'cart_session_id' in request.session:
            del request.session['cart_session_id']
        return redirect('order_success')

class OrderSuccessView(TemplateView):
    template_name = "frontend/order_success.html"

def add_to_cart(request, product_id):
    cart = _get_cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart_item, created = CartItem.objects.get_or_create(cart=cart, product=product)
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    return redirect('cart')

def remove_from_cart(request, item_id):
    cart = _get_cart(request)
    item = get_object_or_404(CartItem, id=item_id, cart=cart)
    item.delete()
    return redirect('cart')

def update_cart_item(request, item_id):
    if request.method == 'POST':
        cart = _get_cart(request)
        item = get_object_or_404(CartItem, id=item_id, cart=cart)
        quantity = int(request.POST.get('quantity', 1))
        if quantity > 0:
            item.quantity = quantity
            item.save()
        else:
            item.delete()
    return redirect('cart')
