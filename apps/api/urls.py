"""
apps/api/urls.py

URL map:
  /api/categories/                  → list
  /api/categories/{slug}/           → detail
  /api/category-about/              → list
  /api/category-about/{id}/         → detail
  /api/motorcycles/                 → list
  /api/motorcycles/{slug}/          → detail
  /api/features/                    → list
  /api/features/{id}/               → detail
  /api/bottom-sections/             → list
  /api/bottom-sections/{id}/        → detail
  /api/about/                       → list
  /api/about/{id}/                  → detail
  /api/leadership/                  → list
  /api/leadership/{id}/             → detail
  /api/gallery/                     → list
  /api/gallery/{id}/                → detail
"""

from rest_framework.routers import DefaultRouter
from .views import (
    ProductCategoryViewSet,
    ProductCategoryAboutViewSet,
    MotorcycleProductViewSet,
    ProductFeatureSectionViewSet,
    ProductCategoryBottomSectionViewSet,
    AboutPageViewSet,
    LeadershipMemberViewSet,
    AboutGalleryViewSet,
)

router = DefaultRouter()

router.register(r'categories', ProductCategoryViewSet, basename='category')
router.register(r'category-about', ProductCategoryAboutViewSet, basename='category-about')
router.register(r'motorcycles', MotorcycleProductViewSet, basename='motorcycle')
router.register(r'features', ProductFeatureSectionViewSet, basename='feature')
router.register(r'bottom-sections', ProductCategoryBottomSectionViewSet, basename='bottom-section')
router.register(r'about', AboutPageViewSet, basename='about')
router.register(r'leadership', LeadershipMemberViewSet, basename='leadership')
router.register(r'gallery', AboutGalleryViewSet, basename='gallery')

urlpatterns = router.urls
