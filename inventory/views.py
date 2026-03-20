from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated # <-- 1. Import the bouncer
from django.db.models import F

from .models import Product, Category, StockMovement
from .serializers import ProductSerializer, CategorySerializer, StockMovementSerializer
from .services import update_stock

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated] # <-- 2. Lock down the Product API

    @action(detail=True, methods=['post'], url_path='adjust-stock')
    def adjust_stock(self, request, pk=None):
        product = self.get_object()
        amount = request.data.get('amount') # Positive or negative integer
        m_type = request.data.get('type')   # e.g., 'sale' or 'purchase'
        note = request.data.get('note', '')

        if not amount or not m_type:
            return Response(
                {"error": "Amount and type are required."}, 
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            update_stock(product, int(amount), m_type, note)
            return Response({"status": "Stock updated", "new_quantity": product.quantity})
        except ValueError as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
            
    @action(detail=True, methods=['get'])
    def history(self, request, pk=None):
        product = self.get_object()
        movements = product.movements.all().order_by('-created_at')
        serializer = StockMovementSerializer(movements, many=True)
        return Response(serializer.data)
    
    def get_queryset(self):
        queryset = Product.objects.all()
        low_stock = self.request.query_params.get('low_stock')
        
        if low_stock == 'true':
            queryset = queryset.filter(quantity__lte=F('min_stock'))
            
        return queryset

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated] # <-- 3. Lock down the Category API

class StockMovementViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = StockMovement.objects.all().order_by('-created_at')
    serializer_class = StockMovementSerializer
    permission_classes = [IsAuthenticated] # <-- 4. Lock down the Movement API