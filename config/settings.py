"""
TagsBikez — Django Settings
Production-ready configuration for the motorcycle showroom backend.
Uses SQLite by default for local dev; switch to PostgreSQL via environment variables.
"""

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# ─────────────────────────────────────────────
# SECURITY
# ─────────────────────────────────────────────
SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY', 'django-insecure-tagsbikez-local-dev-key-change-in-production')

DEBUG = os.environ.get('DJANGO_DEBUG', 'True') == 'True'

ALLOWED_HOSTS = os.environ.get('ALLOWED_HOSTS', 'localhost,127.0.0.1').split(',')

# ─────────────────────────────────────────────
# INSTALLED APPS
# ─────────────────────────────────────────────
DJANGO_APPS = [
    'jazzmin',                              # ← must be BEFORE django.contrib.admin
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
]

THIRD_PARTY_APPS = [
    'rest_framework',
    'django_filters',
    'corsheaders',
]

LOCAL_APPS = [
    'apps.categories',
    'apps.motorcycles',
    'apps.about',
]

INSTALLED_APPS = DJANGO_APPS + THIRD_PARTY_APPS + LOCAL_APPS

# ─────────────────────────────────────────────
# MIDDLEWARE
# ─────────────────────────────────────────────
MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'config.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'config.wsgi.application'

# ─────────────────────────────────────────────
# DATABASE
# ─────────────────────────────────────────────
DB_ENGINE = os.environ.get('DB_ENGINE', 'django.db.backends.sqlite3')

if DB_ENGINE == 'django.db.backends.sqlite3':
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': BASE_DIR / 'db.sqlite3',
        }
    }
else:
    DATABASES = {
        'default': {
            'ENGINE': DB_ENGINE,
            'NAME': os.environ.get('DB_NAME', 'tagsbikez_db'),
            'USER': os.environ.get('DB_USER', 'tagsbikez_user'),
            'PASSWORD': os.environ.get('DB_PASSWORD', 'securepassword'),
            'HOST': os.environ.get('DB_HOST', 'localhost'),
            'PORT': os.environ.get('DB_PORT', '5432'),
        }
    }

# ─────────────────────────────────────────────
# DJANGO REST FRAMEWORK
# ─────────────────────────────────────────────
REST_FRAMEWORK = {
    'DEFAULT_RENDERER_CLASSES': [
        'rest_framework.renderers.JSONRenderer',
    ],
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.SessionAuthentication',
    ],
    'DEFAULT_PAGINATION_CLASS': 'apps.api.pagination.StandardResultsPagination',
    'PAGE_SIZE': 12,
    'DEFAULT_FILTER_BACKENDS': [
        'django_filters.rest_framework.DjangoFilterBackend',
        'rest_framework.filters.OrderingFilter',
    ],
    'EXCEPTION_HANDLER': 'apps.api.exceptions.custom_exception_handler',
}

# ─────────────────────────────────────────────
# CORS
# ─────────────────────────────────────────────
CORS_ALLOWED_ORIGINS = os.environ.get(
    'CORS_ALLOWED_ORIGINS',
    'http://localhost:3000,http://127.0.0.1:3000'
).split(',')

CORS_ALLOW_ALL_ORIGINS = DEBUG

# ─────────────────────────────────────────────
# MEDIA & STATIC
# ─────────────────────────────────────────────
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_DIRS = [BASE_DIR / 'static']

# ─────────────────────────────────────────────
# LOCALISATION
# ─────────────────────────────────────────────
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Asia/Kolkata'
USE_I18N = True
USE_TZ = True

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# ─────────────────────────────────────────────
# PASSWORD VALIDATION
# ─────────────────────────────────────────────
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# ─────────────────────────────────────────────
# JAZZMIN — Admin UI Customization
# Theme: Black sidebar, Red accents, White content
# ─────────────────────────────────────────────
JAZZMIN_SETTINGS = {
    # ── Branding ──────────────────────────────
    "site_title": "TagsBikez Admin",
    "site_header": "TagsBikez",
    "site_brand": "TagsBikez",
    "site_logo": "tagsbikezwhitelogo.png",
    "site_logo_classes": "img-circle",
    "login_logo": "tag7slogo-small.png",
    "login_logo_dark": "tagsbikezwhitelogo.webp",
    "site_icon": "tagsbikezwhitelogo.webp",
    "welcome_sign": "Welcome to TagsBikez Admin",
    "copyright": "TagsBikez © 2025",

    # ── Search ────────────────────────────────
    "search_model": ["auth.user"],
    "user_avatar": None,

    # ── Top Navigation ────────────────────────
    "topmenu_links": [
        {"name": "Home", "url": "admin:index", "permissions": ["auth.view_user"]},
        {"name": "View API", "url": "/api/", "new_window": True},
        {"model": "auth.User"},
    ],

    # ── User Menu ─────────────────────────────
    "usermenu_links": [
        {"model": "auth.user"},
    ],

    # ── Sidebar ───────────────────────────────
    "show_sidebar": True,
    "navigation_expanded": True,
    "hide_apps": [],
    "hide_models": [],

    # Custom sidebar order
    "order_with_respect_to": [
        "categories",
        "categories.ProductCategory",
        "categories.ProductCategoryAbout",
        "categories.ProductCategoryBottomSection",
        "motorcycles",
        "motorcycles.MotorcycleProduct",
        "motorcycles.ProductFeatureSection",
        "about",
        "about.AboutPage",
        "about.LeadershipMember",
        "about.AboutGallery",
        "auth",
    ],

    # ── Sidebar Icons ─────────────────────────
    "icons": {
        "auth":                                    "fas fa-users-cog",
        "auth.user":                               "fas fa-user",
        "auth.Group":                              "fas fa-users",
        "categories.ProductCategory":              "fas fa-tags",
        "categories.ProductCategoryAbout":         "fas fa-info-circle",
        "categories.ProductCategoryBottomSection": "fas fa-layer-group",
        "motorcycles.MotorcycleProduct":           "fas fa-motorcycle",
        "motorcycles.ProductFeatureSection":       "fas fa-star",
        "about.AboutPage":                         "fas fa-file-alt",
        "about.LeadershipMember":                  "fas fa-user-tie",
        "about.AboutGallery":                      "fas fa-images",
    },
    "default_icon_parents": "fas fa-chevron-circle-right",
    "default_icon_children": "fas fa-circle",

    # ── Related Modal ─────────────────────────
    "related_modal_active": True,

    # ── UI Tweaks ─────────────────────────────
    "custom_css": "admin/css/tagsbikez_admin.css",   # ✅ FIXED — correct location
    "custom_js": None,
    "use_google_fonts_cdn": True,
    "show_ui_builder": False,

    # ── Change View ───────────────────────────
    "changeform_format": "horizontal_tabs",
}

JAZZMIN_UI_TWEAKS = {
    "navbar_small_text": False,
    "footer_small_text": False,
    "body_small_text": False,
    "brand_small_text": False,

    # Red accent color throughout
    "accent": "accent-danger",

    # Top navbar — black background
    "navbar": "navbar-dark navbar-danger",
    "no_navbar_border": True,

    # Sidebar — black with red active highlight
    "sidebar": "sidebar-dark-danger",
    "sidebar_nav_small_text": False,
    "sidebar_disable_expand": False,
    "sidebar_nav_child_indent": True,
    "sidebar_nav_compact_style": False,
    "sidebar_nav_legacy_style": False,
    "sidebar_nav_flat_style": False,

    # Dark base theme
    "theme": "darkly",

    # Sticky action buttons at top
    "actions_sticky_top": True,

    # All primary buttons → red
    "button_classes": {
        "primary":   "btn-danger",
        "secondary": "btn-outline-light",
        "info":      "btn-outline-info",
        "warning":   "btn-warning",
        "danger":    "btn-danger",
        "success":   "btn-success",
    },
}