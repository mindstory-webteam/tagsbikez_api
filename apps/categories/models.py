"""
apps/categories/models.py
ProductCategory, ProductCategoryAbout, ProductCategoryBottomSection
"""

from django.db import models
from django.utils.text import slugify


class ProductCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True, blank=True)
    category_image = models.ImageField(upload_to='categories/images/')
    is_active = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['display_order', 'name']
        verbose_name = 'Product Category'
        verbose_name_plural = 'Product Categories'

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class ProductCategoryAbout(models.Model):
    category = models.OneToOneField(
        ProductCategory,
        on_delete=models.CASCADE,
        related_name='about'
    )
    about_image = models.ImageField(upload_to='categories/about/')
    about_name = models.CharField(max_length=200)
    about_description = models.TextField()

    class Meta:
        verbose_name = 'Category About Section'
        verbose_name_plural = 'Category About Sections'

    def __str__(self):
        return f"About — {self.category.name}"


class ProductCategoryBottomSection(models.Model):
    category = models.ForeignKey(
        ProductCategory,
        on_delete=models.CASCADE,
        related_name='bottom_sections'
    )
    about_image = models.ImageField(upload_to='categories/bottom/')
    about_header = models.CharField(max_length=200)
    about_description = models.TextField()
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['display_order']
        verbose_name = 'Category Bottom Section'
        verbose_name_plural = 'Category Bottom Sections'

    def __str__(self):
        return f"{self.category.name} — {self.about_header}"
