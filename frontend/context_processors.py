from .views import _get_cart

def cart_context(request):
    try:
        cart = _get_cart(request)
        return {'cart_count': cart.total_items}
    except Exception:
        return {'cart_count': 0}
