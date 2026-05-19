"""
apps/api/filters.py
django-filter FilterSet classes for each resource.
"""

import django_filters
from apps.categories.models import (
    ProductCategory,
    ProductCategoryAbout,
    ProductCategoryBottomSection,
)
from apps.motorcycles.models import MotorcycleProduct, ProductFeatureSection
from apps.about.models import AboutPage, LeadershipMember, AboutGallery


class ProductCategoryFilter(django_filters.FilterSet):
    is_active = django_filters.BooleanFilter(field_name='is_active')
    name = django_filters.CharFilter(field_name='name', lookup_expr='icontains')

    class Meta:
        model = ProductCategory
        fields = ['is_active', 'name']


class ProductCategoryAboutFilter(django_filters.FilterSet):
    category = django_filters.CharFilter(field_name='category__slug', lookup_expr='exact')

    class Meta:
        model = ProductCategoryAbout
        fields = ['category']


class ProductCategoryBottomSectionFilter(django_filters.FilterSet):
    category = django_filters.CharFilter(field_name='category__slug', lookup_expr='exact')

    class Meta:
        model = ProductCategoryBottomSection
        fields = ['category']


class MotorcycleProductFilter(django_filters.FilterSet):
    category = django_filters.CharFilter(field_name='category__slug', lookup_expr='exact')
    is_active = django_filters.BooleanFilter(field_name='is_active')

    class Meta:
        model = MotorcycleProduct
        fields = ['category', 'is_active']


class ProductFeatureSectionFilter(django_filters.FilterSet):
    motorcycle = django_filters.CharFilter(field_name='motorcycle__slug', lookup_expr='exact')

    class Meta:
        model = ProductFeatureSection
        fields = ['motorcycle']


class AboutPageFilter(django_filters.FilterSet):
    is_active = django_filters.BooleanFilter(field_name='is_active')

    class Meta:
        model = AboutPage
        fields = ['is_active']


class LeadershipMemberFilter(django_filters.FilterSet):
    about_page = django_filters.NumberFilter(field_name='about_page__id')
    is_active = django_filters.BooleanFilter(field_name='is_active')

    class Meta:
        model = LeadershipMember
        fields = ['about_page', 'is_active']


class AboutGalleryFilter(django_filters.FilterSet):
    about_page = django_filters.NumberFilter(field_name='about_page__id')
    is_active = django_filters.BooleanFilter(field_name='is_active')

    class Meta:
        model = AboutGallery
        fields = ['about_page', 'is_active']
