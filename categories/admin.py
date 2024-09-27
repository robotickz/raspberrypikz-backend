from django.contrib import admin

from categories.models import Category


class CategoryAdmin(admin.ModelAdmin):
    fields = ['name']
    readonly_fields = ['slug']
    list_display = ['name', 'slug']


admin.site.register(Category, CategoryAdmin)
