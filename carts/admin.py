from django.contrib import admin

from carts.models import Cart


class CartAdmin(admin.ModelAdmin):
    fields = ['product', 'amount']
    list_display = ['product', 'amount']


admin.site.register(Cart, CartAdmin)
