from django.contrib import admin
from .models import Customer, Category, Product


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ("first_name", "last_name", "email", "phone", "is_active", "created_at")
    search_fields = ("first_name", "last_name", "email", "phone")
    list_filter = ("is_active", "created_at")


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "is_active", "created_at")
    search_fields = ("name",)
    list_filter = ("is_active", "created_at")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "price", "weight_kg", "is_eggless", "is_vegan", "stock", "is_active")
    search_fields = ("name", "category__name")
    list_filter = ("category", "is_eggless", "is_vegan", "is_active")
