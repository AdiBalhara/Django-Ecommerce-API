from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import OrderItem

@receiver(post_save, sender=OrderItem)
def decrement_stock(sender, instance, created, **kwargs):
    if created and instance.product:
        instance.product.stock -= instance.quantity
        instance.product.save()
