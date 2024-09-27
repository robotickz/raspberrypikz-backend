from typing import List

from django.shortcuts import get_object_or_404
from ninja import Router, ModelSchema, Schema

from .models import Category

router = Router(tags=['categories'])


class CategorySchema(ModelSchema):
    class Meta:
        model = Category
        fields = "__all__"


class CreateCategorySchema(Schema):
    name: str


@router.get('/', response=List[CategorySchema])
def get_categories(request):
    return Category.objects.all()


@router.get('/{category_id}', response=CategorySchema)
def get_category(request, category_id: int):
    return get_object_or_404(Category, pk=category_id)


@router.get('/by_slug/{slug}', response=CategorySchema)
def get_category_by_slug(request, slug: str):
    return get_object_or_404(Category, slug=slug)
