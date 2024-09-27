from django.contrib import admin

from deliveries.models import Delivery


class DeliveryAdmin(admin.ModelAdmin):
    fields = [
        'first_name',
        'last_name',
        'email',
        'phone',
        'is_organization',
        'organization',
        'address',
        'locality',
        'region',
        'zip_code'
    ]
    list_display = [
        'first_name',
        'last_name',
        'email',
        'phone'
    ]


admin.site.register(Delivery, DeliveryAdmin)
