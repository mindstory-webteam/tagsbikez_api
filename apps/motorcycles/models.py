"""
apps/motorcycles/models.py
MotorcycleProduct and ProductFeatureSection
"""

from django.db import models
from django.utils.text import slugify
from apps.categories.models import ProductCategory


class MotorcycleProduct(models.Model):
    category = models.ForeignKey(
        ProductCategory,
        on_delete=models.PROTECT,
        related_name='motorcycles'
    )
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    short_description = models.TextField(blank=True)

    featured_image = models.ImageField(upload_to='motorcycles/featured/')
    banner_image = models.ImageField(upload_to='motorcycles/banners/')

    engine_cc = models.CharField(max_length=50, blank=True)
    power = models.CharField(max_length=100, blank=True)
    torque = models.CharField(max_length=100, blank=True)

    brochure_file = models.FileField(
        upload_to='motorcycles/brochures/',
        blank=True,
        null=True
    )

    is_active = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['display_order', 'name']
        verbose_name = 'Motorcycle Product'
        verbose_name_plural = 'Motorcycle Products'

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.category.name} — {self.name}"


class ProductFeatureSection(models.Model):
    motorcycle = models.ForeignKey(
        MotorcycleProduct,
        on_delete=models.CASCADE,
        related_name='features'
    )
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='motorcycles/features/')
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['display_order']
        verbose_name = 'Product Feature Section'
        verbose_name_plural = 'Product Feature Sections'

    def __str__(self):
        return f"{self.motorcycle.name} — {self.title}"
