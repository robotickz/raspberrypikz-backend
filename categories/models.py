from django.db import models
from slugify import slugify_ru


class Category(models.Model):
    name = models.CharField(max_length=50)
    slug = models.SlugField(max_length=50, unique=True, blank=True)

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.id:
            self.slug = slugify_ru(self.name, to_lower=True)
        super().save(*args, **kwargs)
