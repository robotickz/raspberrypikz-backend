from typing import List

from django.shortcuts import get_object_or_404
from ninja import Router, Schema, Field

from .models import Product

router = Router(tags=['products'])


class CategorySchema(Schema):
    id: int
    name: str
    slug: str


class ImageSchema(Schema):
    name: str
    url: str


class ProductSchema(Schema):
    id: int
    name: str
    price: int
    amount: int
    description: str
    meta_description: str
    keywords: str
    category: CategorySchema
    images: List[ImageSchema]


@router.get('/', response=List[ProductSchema])
def get_products(request):
    return Product.objects.all()


@router.get('/{product_id}', response=ProductSchema)
def get_product(request, product_id: int):
    return get_object_or_404(Product, pk=product_id)


@router.get('/by_category/{category_id}', response=List[ProductSchema])
def get_products_by_category(request, category_id: int):
    return Product.objects.filter(category__pk=category_id)
