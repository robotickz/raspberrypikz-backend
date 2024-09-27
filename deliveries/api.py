from typing import Optional

from ninja import Router, Schema, ModelSchema

from .models import Delivery
from raspberrypi_shop_backend.utils import ip_whitelist

router = Router(tags=['deliveries'])


class DeliverySchema(ModelSchema):
    class Meta:
        model = Delivery
        fields = '__all__'


class CreateDeliverySchema(Schema):
    first_name: str
    last_name: str
    organization: Optional[str] = 'не указанно'
    address: Optional[str] = 'не указанно'
    locality: Optional[str] = 'не указанно'
    region: Optional[str] = 'не указанно'
    zip_code: Optional[str] = 'не указанно'
    phone: str
    email: str
    is_organization: bool


@router.post('/', response=DeliverySchema, auth=ip_whitelist)
def create_delivery(request, payload: CreateDeliverySchema):
    return Delivery.objects.create(**payload.dict())
