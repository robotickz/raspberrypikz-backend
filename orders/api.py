from typing import List

from django.shortcuts import get_object_or_404
from ninja import Router, Schema, ModelSchema
from ninja.errors import HttpError

from carts.models import Cart
from deliveries.models import Delivery
from .models import Order
from raspberrypi_shop_backend.utils import ip_whitelist

router = Router(tags=['orders'])


class OrderSchema(ModelSchema):
    class Meta:
        model = Order
        fields = '__all__'


class CreateOrderSchema(Schema):
    delivery: int
    carts: List[int]


class PaymentStatusSchema(Schema):
    order_id: str
    status: str


@router.post('/', response=OrderSchema, auth=ip_whitelist)
def create_order(request, payload: CreateOrderSchema):
    delivery = get_object_or_404(Delivery, pk=payload.delivery)
    order = Order.objects.create(delivery=delivery)
    for cart_id in payload.carts:
        new_cart = get_object_or_404(Cart, pk=cart_id)
        new_cart.product.decrease_amount(new_cart.amount)
        order.carts.add(new_cart)
    return order


@router.post('/payment_status')
def payment_status(request, payload: PaymentStatusSchema):
    order = get_object_or_404(Order, pk=payload.order_id)
    status = 'CM' if payload.status == 'completed' else 'CN'
    order.status = status
    order.save()
    return HttpError(200, 'OK')
