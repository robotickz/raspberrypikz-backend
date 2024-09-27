from django.contrib import admin

from orders.models import Order


class OrderAdmin(admin.ModelAdmin):
    fields = ['number', 'status', 'delivery', 'carts']
    list_display = ['number', 'status', 'created', 'updated']


admin.site.register(Order, OrderAdmin)
