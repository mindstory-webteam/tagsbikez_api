from django.contrib import admin
from .models import MotorcycleProduct, ProductFeatureSection


class ProductFeatureSectionInline(admin.TabularInline):
    model = ProductFeatureSection
    extra = 0


@admin.register(MotorcycleProduct)
class MotorcycleProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'engine_cc', 'display_order', 'is_active', 'created_at']
    list_editable = ['display_order', 'is_active']
    list_filter = ['category', 'is_active']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name', 'short_description']
    inlines = [ProductFeatureSectionInline]


@admin.register(ProductFeatureSection)
class ProductFeatureSectionAdmin(admin.ModelAdmin):
    list_display = ['motorcycle', 'title', 'display_order']
    list_editable = ['display_order']
    list_filter = ['motorcycle']
