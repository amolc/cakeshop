from django.shortcuts import render
from django.views.generic import TemplateView, ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from api.models import Category, Product, Customer

# Dashboard
class DashboardView(TemplateView):
    template_name = "adminpanel/dashboard.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['category_count'] = Category.objects.count()
        context['product_count'] = Product.objects.count()
        context['customer_count'] = Customer.objects.count()
        context['recent_products'] = Product.objects.order_by('-created_at')[:5]
        return context

# Category CRUD
class CategoryListView(ListView):
    model = Category
    template_name = "adminpanel/category_list.html"
    context_object_name = "categories"

class CategoryCreateView(CreateView):
    model = Category
    template_name = "adminpanel/category_form.html"
    fields = ['name', 'description', 'is_active']
    success_url = reverse_lazy('category-list')

class CategoryUpdateView(UpdateView):
    model = Category
    template_name = "adminpanel/category_form.html"
    fields = ['name', 'description', 'is_active']
    success_url = reverse_lazy('category-list')

class CategoryDeleteView(DeleteView):
    model = Category
    template_name = "adminpanel/category_confirm_delete.html"
    success_url = reverse_lazy('category-list')

# Product CRUD
class ProductListView(ListView):
    model = Product
    template_name = "adminpanel/product_list.html"
    context_object_name = "products"

class ProductCreateView(CreateView):
    model = Product
    template_name = "adminpanel/product_form.html"
    fields = ['category', 'name', 'description', 'price', 'weight_kg', 'is_eggless', 'is_vegan', 'ingredients', 'allergens', 'stock', 'is_active']
    success_url = reverse_lazy('product-list')

class ProductUpdateView(UpdateView):
    model = Product
    template_name = "adminpanel/product_form.html"
    fields = ['category', 'name', 'description', 'price', 'weight_kg', 'is_eggless', 'is_vegan', 'ingredients', 'allergens', 'stock', 'is_active']
    success_url = reverse_lazy('product-list')

class ProductDeleteView(DeleteView):
    model = Product
    template_name = "adminpanel/product_confirm_delete.html"
    success_url = reverse_lazy('product-list')

# Customer CRUD
class CustomerListView(ListView):
    model = Customer
    template_name = "adminpanel/customer_list.html"
    context_object_name = "customers"

class CustomerCreateView(CreateView):
    model = Customer
    template_name = "adminpanel/customer_form.html"
    fields = ['first_name', 'last_name', 'email', 'phone', 'address_line1', 'city', 'state', 'postal_code', 'is_active']
    success_url = reverse_lazy('customer-list')

class CustomerUpdateView(UpdateView):
    model = Customer
    template_name = "adminpanel/customer_form.html"
    fields = ['first_name', 'last_name', 'email', 'phone', 'address_line1', 'city', 'state', 'postal_code', 'is_active']
    success_url = reverse_lazy('customer-list')

class CustomerDeleteView(DeleteView):
    model = Customer
    template_name = "adminpanel/customer_confirm_delete.html"
    success_url = reverse_lazy('customer-list')
