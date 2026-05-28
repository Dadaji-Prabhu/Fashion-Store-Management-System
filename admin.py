from django.contrib import admin
from .models import Category, SubCategory, Product, Order

# ---------- CATEGORY ----------
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


# ---------- SUBCATEGORY ----------
@admin.register(SubCategory)
class SubCategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'category')
    list_filter = ('category',)
    search_fields = ('name',)


# ---------- PRODUCT ----------
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'subcategory', 'price')
    list_filter = ('subcategory',)
    search_fields = ('name',)


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'full_name',
        'phone',
        'payment_method',
        'total_amount',
        'status',
        'created_at',
    )

    list_filter = ('status', 'payment_method', 'created_at')
    search_fields = ('full_name', 'phone')
    list_editable = ('status',)
    ordering = ('-created_at',)


from .models import ProductRating
admin.site.register(ProductRating)

