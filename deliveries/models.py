from django.db import models


class Delivery(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    organization = models.CharField(max_length=50, default='не указанно')
    address = models.CharField(max_length=100, default='не указанно')
    locality = models.CharField(max_length=100, default='не указанно')
    region = models.CharField(max_length=100, default='не указанно')
    zip_code = models.CharField(max_length=20, default='не указанно')
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    is_organization = models.BooleanField(default=False)

    def __str__(self):
        return f'{self.first_name} {self.last_name}'
