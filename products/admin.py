from django.contrib import admin

from products.models import Product, Image


class ImageAdmin(admin.ModelAdmin):
    fields = ['name', 'url']


class ProductAdmin(admin.ModelAdmin):
    fields = ['name', 'price', 'amount', 'description', 'meta_description', 'keywords', 'category', 'images']
    list_display = ['name', 'amount', 'price', 'category']



admin.site.register(Product, ProductAdmin)
admin.site.register(Image, ImageAdmin)
