from django.contrib import admin
from .models import Category, Product, StockMovement, Supplier

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', 'created_at')
    search_fields = ('name',)

@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone')

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    # What columns to show in the list view
    list_display = ('sku', 'name', 'category', 'selling_price', 'quantity', 'status_alert')
    
    # Adding filters on the right side
    list_filter = ('category', 'brand')
    
    # Search box for SKU and Name
    search_fields = ('sku', 'name', 'brand')
    
    # Make the list editable for quick price changes
    list_editable = ('selling_price',)

    # Custom column to show a Red/Green status for low stock
    def status_alert(self, obj):
        if obj.is_low_stock:
            return "⚠️ Low Stock"
        return "✅ OK"
    status_alert.short_description = 'Status'

@admin.register(StockMovement)
class StockMovementAdmin(admin.ModelAdmin):
    list_display = ('product', 'quantity', 'movement_type', 'created_at')
    list_filter = ('movement_type', 'created_at')
    date_hierarchy = 'created_at' # Adds a nice date drill-down at the top
    readonly_fields = ('created_at',) # History shouldn't be edited