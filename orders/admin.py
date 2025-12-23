from django.contrib import admin
from .models import Order, OrderItem

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0

class OrderAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'full_name',
        'email',
        'status',
        'paid',
        'created_at'
    )

    list_filter = ('status', 'paid', 'created_at')
    list_editable = ('status',)
    search_fields = ('full_name', 'email')
    inlines = [OrderItemInline]

admin.site.register(Order, OrderAdmin)
