from rest_framework import serializers
from .models import Product, Category, StockMovement, Supplier

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

class SupplierSerializer(serializers.ModelSerializer):
    class Meta:
        model = Supplier
        fields = '__all__'

class ProductSerializer(serializers.ModelSerializer):
    # This shows the category name instead of just the ID
    category_name = serializers.ReadOnlyField(source='category.name')
    is_low_stock = serializers.ReadOnlyField()

    class Meta:
        model = Product
        fields = [
            'id', 'sku', 'name', 'brand', 'category', 'category_name', 
            'buying_price', 'selling_price', 'quantity', 'min_stock', 
            'is_low_stock', 'image'
        ]
        # We make quantity read_only so it's only updated via StockMovements
        read_only_fields = ['quantity']

class StockMovementSerializer(serializers.ModelSerializer):
    product_name = serializers.ReadOnlyField(source='product.name')

    class Meta:
        model = StockMovement
        fields = '__all__'
    
