from django.db import models

from carts.models import Cart
from deliveries.models import Delivery


class Order(models.Model):
    STATUS_CHOICES = (
        ('PN', 'pending'),
        ('CM', 'completed'),
        ('CN', 'canceled'),
    )

    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    number = models.PositiveIntegerField(unique=True)
    status = models.CharField(max_length=2, choices=STATUS_CHOICES, default='PN')
    delivery = models.ForeignKey(Delivery, on_delete=models.SET_NULL, null=True)
    carts = models.ManyToManyField(Cart, blank=True)

    def __str__(self):
        return str(self.number)

    @staticmethod
    def get_last_number():
        orders = Order.objects.all()
        last_order = orders.last().number if orders.count() > 0 else 1017
        return last_order + 1


    def save(self, *args, **kwargs):
        if not self.id:
            self.number = self.get_last_number()
        else:
            pass # send telegram message about new status
        if self.status == 'CN':
            for cart in self.carts.all():
                cart.product.increase_amount(cart.amount)
        super().save(*args, **kwargs)
