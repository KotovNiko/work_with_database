from django.db import models
from django.utils.text import slugify
from django.core.validators import MinValueValidator

class Phone(models.Model):
    name = models.CharField(max_length=255, verbose_name='Название')
    price = models.PositiveIntegerField(
        validators=[MinValueValidator(0)],
        verbose_name='Цена'
    )
    image = models.CharField(max_length=500, blank=True, null=True, verbose_name='Изображение')
    release_date = models.DateField(verbose_name='Дата выхода')
    lte_exists = models.BooleanField(verbose_name='Есть LTE')
    slug = models.SlugField(unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            self.slug = base_slug
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
