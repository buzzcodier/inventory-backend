from django.db import transaction
from .models import StockMovement

def update_stock(product, amount, m_type, note=""):
    """
    Handles stock changes safely. 
    'amount' should be positive for additions, negative for reductions.
    """
    with transaction.atomic():
        # 1. Check if we have enough stock for a reduction
        if amount < 0 and (product.quantity + amount) < 0:
            raise ValueError(f"Insufficient stock for {product.name}. Current: {product.quantity}")

        # 2. Update the Product balance
        product.quantity += amount
        product.save()

        # 3. Record the movement history
        StockMovement.objects.create(
            product=product,
            quantity=amount,
            movement_type=m_type,
            note=note
        )
    return product
