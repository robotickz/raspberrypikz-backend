from django.db import models

from markdownfield.models import MarkdownField, RenderedMarkdownField
from markdownfield.validators import VALIDATOR_STANDARD


class Image(models.Model):
    name = models.CharField(max_length=100)
    url = models.URLField()

    def __str__(self):
        return self.name



class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.PositiveIntegerField(default=0)
    amount = models.PositiveIntegerField(default=0)
    description = MarkdownField(rendered_field='description_rendered', validator=VALIDATOR_STANDARD)
    description_rendered = RenderedMarkdownField()
    meta_description = models.TextField()
    keywords = models.TextField()
    category = models.ForeignKey(
        'categories.Category',
        on_delete=models.SET_NULL,
        null=True,
        related_name='products'
    )
    images = models.ManyToManyField(Image, blank=True)

    def __str__(self):
        return self.name

    def decrease_amount(self, amount):
        if self.amount - amount >= 0:
            self.amount -= amount
        else:
            self.amount = 0
        self.save()

    def increase_amount(self, amount):
        self.amount += amount
        self.save()
