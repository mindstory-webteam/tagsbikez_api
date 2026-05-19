"""
apps/api/views.py
All DRF ViewSets for TagsBikez.
"""

from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend

from apps.categories.models import (
    ProductCategory,
    ProductCategoryAbout,
    ProductCategoryBottomSection,
)
from apps.motorcycles.models import MotorcycleProduct, ProductFeatureSection
from apps.about.models import AboutPage, LeadershipMember, AboutGallery

from .serializers import (
    ProductCategoryListSerializer,
    ProductCategoryDetailSerializer,
    ProductCategoryAboutSerializer,
    ProductCategoryBottomSectionSerializer,
    MotorcycleProductListSerializer,
    MotorcycleProductDetailSerializer,
    ProductFeatureSectionSerializer,
    AboutPageListSerializer,
    AboutPageDetailSerializer,
    LeadershipMemberSerializer,
    AboutGallerySerializer,
)
from .filters import (
    ProductCategoryFilter,
    ProductCategoryAboutFilter,
    ProductCategoryBottomSectionFilter,
    MotorcycleProductFilter,
    ProductFeatureSectionFilter,
    AboutPageFilter,
    LeadershipMemberFilter,
    AboutGalleryFilter,
)
from .pagination import StandardResultsPagination


class ProductCategoryViewSet(viewsets.ReadOnlyModelViewSet):
    """
    GET /api/categories/         — list active categories
    GET /api/categories/{slug}/  — detail with about + bottom sections
    """
    lookup_field = 'slug'
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_class = ProductCategoryFilter
    ordering_fields = ['display_order', 'name']
    ordering = ['display_order']
    pagination_class = StandardResultsPagination

    def get_queryset(self):
        return (
            ProductCategory.objects
            .filter(is_active=True)
            .prefetch_related('bottom_sections')
            .select_related('about')
        )

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return ProductCategoryDetailSerializer
        return ProductCategoryListSerializer


class ProductCategoryAboutViewSet(viewsets.ReadOnlyModelViewSet):
    """
    GET /api/category-about/       — list
    GET /api/category-about/{id}/  — detail
    Filter: ?category=<slug>
    """
    serializer_class = ProductCategoryAboutSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = ProductCategoryAboutFilter
    pagination_class = StandardResultsPagination

    def get_queryset(self):
        return ProductCategoryAbout.objects.select_related('category').all()


class MotorcycleProductViewSet(viewsets.ReadOnlyModelViewSet):
    """
    GET /api/motorcycles/              — list active bikes
    GET /api/motorcycles/{slug}/       — detail with features
    Filter: ?category=<slug>
    """
    lookup_field = 'slug'
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_class = MotorcycleProductFilter
    ordering_fields = ['display_order', 'name', 'created_at']
    ordering = ['display_order']
    pagination_class = StandardResultsPagination

    def get_queryset(self):
        return (
            MotorcycleProduct.objects
            .filter(is_active=True)
            .select_related('category')
            .prefetch_related('features')
        )

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return MotorcycleProductDetailSerializer
        return MotorcycleProductListSerializer


class ProductFeatureSectionViewSet(viewsets.ReadOnlyModelViewSet):
    """
    GET /api/features/       — list
    GET /api/features/{id}/  — detail
    Filter: ?motorcycle=<slug>
    """
    serializer_class = ProductFeatureSectionSerializer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_class = ProductFeatureSectionFilter
    ordering_fields = ['display_order']
    ordering = ['display_order']
    pagination_class = StandardResultsPagination

    def get_queryset(self):
        return ProductFeatureSection.objects.select_related('motorcycle').all()


class ProductCategoryBottomSectionViewSet(viewsets.ReadOnlyModelViewSet):
    """
    GET /api/bottom-sections/       — list
    GET /api/bottom-sections/{id}/  — detail
    Filter: ?category=<slug>
    """
    serializer_class = ProductCategoryBottomSectionSerializer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_class = ProductCategoryBottomSectionFilter
    ordering_fields = ['display_order']
    ordering = ['display_order']
    pagination_class = StandardResultsPagination

    def get_queryset(self):
        return ProductCategoryBottomSection.objects.select_related('category').all()


class AboutPageViewSet(viewsets.ReadOnlyModelViewSet):
    """
    GET /api/about/       — list (typically one active record)
    GET /api/about/{id}/  — detail with leadership + gallery
    Filter: ?is_active=true
    """
    filter_backends = [DjangoFilterBackend]
    filterset_class = AboutPageFilter
    pagination_class = StandardResultsPagination

    def get_queryset(self):
        return AboutPage.objects.prefetch_related('leadership', 'gallery').all()

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return AboutPageDetailSerializer
        return AboutPageListSerializer


class LeadershipMemberViewSet(viewsets.ReadOnlyModelViewSet):
    """
    GET /api/leadership/       — list
    GET /api/leadership/{id}/  — detail
    Filter: ?about_page=1&is_active=true
    """
    serializer_class = LeadershipMemberSerializer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_class = LeadershipMemberFilter
    ordering_fields = ['display_order']
    ordering = ['display_order']
    pagination_class = StandardResultsPagination

    def get_queryset(self):
        return LeadershipMember.objects.filter(is_active=True).select_related('about_page')


class AboutGalleryViewSet(viewsets.ReadOnlyModelViewSet):
    """
    GET /api/gallery/       — list
    GET /api/gallery/{id}/  — detail
    Filter: ?about_page=1&is_active=true
    """
    serializer_class = AboutGallerySerializer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_class = AboutGalleryFilter
    ordering_fields = ['display_order']
    ordering = ['display_order']
    pagination_class = StandardResultsPagination

    def get_queryset(self):
        return AboutGallery.objects.filter(is_active=True).select_related('about_page')
