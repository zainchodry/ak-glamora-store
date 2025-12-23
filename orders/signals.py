from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Order
from .emails import send_order_status_update_email

@receiver(post_save, sender=Order)
def order_status_email(sender, instance, created, **kwargs):
    if not created:
        send_order_status_update_email(instance)
