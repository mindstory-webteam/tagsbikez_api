"""
TagsBikez — Root URL Configuration
All API routes are versioned under /api/
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.http import JsonResponse

def api_root(request):
    return JsonResponse({
        "message": "TagsBikez API is running 🚀",
        "version": "v1",
        "endpoints": {
            "admin": "/admin/",
            "api": "/api/",
        },
        "status": "live"
    })

urlpatterns = [
    path('', api_root),                          # ← Add this
    path('admin/', admin.site.urls),
    path('api/', include('apps.api.urls')),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)