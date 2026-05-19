"""
apps/api/serializers.py
All DRF serializers for TagsBikez.
"""

from rest_framework import serializers
from apps.categories.models import (
    ProductCategory,
    ProductCategoryAbout,
    ProductCategoryBottomSection,
)
from apps.motorcycles.models import MotorcycleProduct, ProductFeatureSection
from apps.about.models import AboutPage, LeadershipMember, AboutGallery


# ─────────────────────────────────────────────────────────
# HELPER MIXIN — resolves absolute media URLs
# ─────────────────────────────────────────────────────────
class AbsoluteURLMixin:
    def _abs(self, field_file):
        if not field_file:
            return None
        request = self.context.get('request')
        if request:
            return request.build_absolute_uri(field_file.url)
        return field_file.url


# ─────────────────────────────────────────────────────────
# CATEGORY ABOUT
# ─────────────────────────────────────────────────────────
class ProductCategoryAboutSerializer(AbsoluteURLMixin, serializers.ModelSerializer):
    about_image_url = serializers.SerializerMethodField()

    class Meta:
        model = ProductCategoryAbout
        fields = ['id', 'about_name', 'about_description', 'about_image_url']

    def get_about_image_url(self, obj):
        return self._abs(obj.about_image)


# ─────────────────────────────────────────────────────────
# CATEGORY BOTTOM SECTION
# ─────────────────────────────────────────────────────────
class ProductCategoryBottomSectionSerializer(AbsoluteURLMixin, serializers.ModelSerializer):
    about_image_url = serializers.SerializerMethodField()

    class Meta:
        model = ProductCategoryBottomSection
        fields = [
            'id', 'about_header', 'about_description',
            'about_image_url', 'display_order'
        ]

    def get_about_image_url(self, obj):
        return self._abs(obj.about_image)


# ─────────────────────────────────────────────────────────
# PRODUCT CATEGORY — list
# ─────────────────────────────────────────────────────────
class ProductCategoryListSerializer(AbsoluteURLMixin, serializers.ModelSerializer):
    category_image_url = serializers.SerializerMethodField()

    class Meta:
        model = ProductCategory
        fields = [
            'id', 'name', 'slug',
            'category_image_url', 'display_order', 'is_active'
        ]

    def get_category_image_url(self, obj):
        return self._abs(obj.category_image)


# ─────────────────────────────────────────────────────────
# PRODUCT CATEGORY — detail
# ─────────────────────────────────────────────────────────
class ProductCategoryDetailSerializer(AbsoluteURLMixin, serializers.ModelSerializer):
    category_image_url = serializers.SerializerMethodField()
    about = ProductCategoryAboutSerializer(read_only=True)
    bottom_sections = ProductCategoryBottomSectionSerializer(many=True, read_only=True)

    class Meta:
        model = ProductCategory
        fields = [
            'id', 'name', 'slug', 'category_image_url',
            'display_order', 'is_active',
            'about',
            'bottom_sections',
        ]

    def get_category_image_url(self, obj):
        return self._abs(obj.category_image)


# ─────────────────────────────────────────────────────────
# FEATURE SECTION
# ─────────────────────────────────────────────────────────
class ProductFeatureSectionSerializer(AbsoluteURLMixin, serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = ProductFeatureSection
        fields = ['id', 'title', 'description', 'image_url', 'display_order']

    def get_image_url(self, obj):
        return self._abs(obj.image)


# ─────────────────────────────────────────────────────────
# MOTORCYCLE PRODUCT — list
# ─────────────────────────────────────────────────────────
class MotorcycleProductListSerializer(AbsoluteURLMixin, serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    category_slug = serializers.CharField(source='category.slug', read_only=True)
    featured_image_url = serializers.SerializerMethodField()

    class Meta:
        model = MotorcycleProduct
        fields = [
            'id', 'name', 'slug', 'short_description',
            'featured_image_url',
            'engine_cc', 'power', 'torque',
            'category_name', 'category_slug',
            'display_order', 'is_active', 'created_at',
        ]

    def get_featured_image_url(self, obj):
        return self._abs(obj.featured_image)


# ─────────────────────────────────────────────────────────
# MOTORCYCLE PRODUCT — detail
# ─────────────────────────────────────────────────────────
class MotorcycleProductDetailSerializer(AbsoluteURLMixin, serializers.ModelSerializer):
    category = ProductCategoryListSerializer(read_only=True)
    featured_image_url = serializers.SerializerMethodField()
    banner_image_url = serializers.SerializerMethodField()
    brochure_url = serializers.SerializerMethodField()
    features = ProductFeatureSectionSerializer(many=True, read_only=True)

    class Meta:
        model = MotorcycleProduct
        fields = [
            'id', 'name', 'slug', 'short_description',
            'featured_image_url', 'banner_image_url',
            'engine_cc', 'power', 'torque',
            'brochure_url',
            'category',
            'features',
            'display_order', 'is_active', 'created_at',
        ]

    def get_featured_image_url(self, obj):
        return self._abs(obj.featured_image)

    def get_banner_image_url(self, obj):
        return self._abs(obj.banner_image)

    def get_brochure_url(self, obj):
        return self._abs(obj.brochure_file)


# ─────────────────────────────────────────────────────────
# LEADERSHIP MEMBER
# ─────────────────────────────────────────────────────────
class LeadershipMemberSerializer(AbsoluteURLMixin, serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = LeadershipMember
        fields = [
            'id', 'position', 'description',
            'image_url', 'display_order', 'is_active'
        ]

    def get_image_url(self, obj):
        return self._abs(obj.image)


# ─────────────────────────────────────────────────────────
# ABOUT GALLERY
# ─────────────────────────────────────────────────────────
class AboutGallerySerializer(AbsoluteURLMixin, serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = AboutGallery
        fields = ['id', 'image_url', 'display_order', 'is_active']

    def get_image_url(self, obj):
        return self._abs(obj.image)


# ─────────────────────────────────────────────────────────
# ABOUT PAGE — list
# ─────────────────────────────────────────────────────────
class AboutPageListSerializer(AbsoluteURLMixin, serializers.ModelSerializer):
    banner_image_url = serializers.SerializerMethodField()

    class Meta:
        model = AboutPage
        fields = ['id', 'title', 'description', 'banner_image_url', 'is_active']

    def get_banner_image_url(self, obj):
        return self._abs(obj.banner_image)


# ─────────────────────────────────────────────────────────
# ABOUT PAGE — detail
# ─────────────────────────────────────────────────────────
class AboutPageDetailSerializer(AbsoluteURLMixin, serializers.ModelSerializer):
    banner_image_url = serializers.SerializerMethodField()
    leadership = LeadershipMemberSerializer(many=True, read_only=True)
    gallery = AboutGallerySerializer(many=True, read_only=True)

    class Meta:
        model = AboutPage
        fields = [
            'id', 'title', 'description', 'banner_image_url',
            'is_active',
            'leadership',
            'gallery',
        ]

    def get_banner_image_url(self, obj):
        return self._abs(obj.banner_image)
