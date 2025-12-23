from django.core.mail import send_mail
from django.conf import settings

def send_order_confirmation_email(order):
    subject = f"Order Confirmation - AK Glamora Store (Order #{order.id})"
    message = f"""
Hello {order.full_name},

Thank you for shopping at AK Glamora Store!

Your order ID is: {order.id}
Order Status: {order.status}

We will notify you once your order status changes.

Regards,
AK Glamora Store Team
"""

    send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        [order.email],
        fail_silently=False,
    )


def send_order_status_update_email(order):
    subject = f"Order Update - AK Glamora Store (Order #{order.id})"
    message = f"""
Hello {order.full_name},

Your order status has been updated.

Order ID: {order.id}
Current Status: {order.status.upper()}

Thank you for choosing AK Glamora Store.

Regards,
AK Glamora Store Team
"""

    send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        [order.email],
        fail_silently=False,
    )
