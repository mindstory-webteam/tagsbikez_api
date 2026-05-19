from django.contrib import admin
from .models import ProductCategory, ProductCategoryAbout, ProductCategoryBottomSection


class ProductCategoryAboutInline(admin.StackedInline):
    model = ProductCategoryAbout
    extra = 0


class ProductCategoryBottomSectionInline(admin.TabularInline):
    model = ProductCategoryBottomSection
    extra = 0


@admin.register(ProductCategory)
class ProductCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'display_order', 'is_active']
    list_editable = ['display_order', 'is_active']
    prepopulated_fields = {'slug': ('name',)}
    inlines = [ProductCategoryAboutInline, ProductCategoryBottomSectionInline]


@admin.register(ProductCategoryAbout)
class ProductCategoryAboutAdmin(admin.ModelAdmin):
    list_display = ['category', 'about_name']


@admin.register(ProductCategoryBottomSection)
class ProductCategoryBottomSectionAdmin(admin.ModelAdmin):
    list_display = ['category', 'about_header', 'display_order']
    list_editable = ['display_order']
