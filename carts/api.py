from django.shortcuts import get_object_or_404
from ninja import Router, Schema

from products.models import Product
from raspberrypi_shop_backend.utils import ip_whitelist
from .models import Cart
from products.api import ProductSchema

router = Router(tags=['carts'])


class CartSchema(Schema):
    id: int
    product: ProductSchema
    amount: int


class CreateCartSchema(Schema):
    product: int
    amount: int


@router.post('/', response=CartSchema, auth=ip_whitelist)
def create_cart(request, payload: CreateCartSchema):
    product = get_object_or_404(Product, pk=payload.product)
    return Cart.objects.create(product=product, amount=payload.amount)
