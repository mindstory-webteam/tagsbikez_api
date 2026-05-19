from django.contrib import admin
from .models import AboutPage, LeadershipMember, AboutGallery


class LeadershipMemberInline(admin.TabularInline):
    model = LeadershipMember
    extra = 0


class AboutGalleryInline(admin.TabularInline):
    model = AboutGallery
    extra = 0


@admin.register(AboutPage)
class AboutPageAdmin(admin.ModelAdmin):
    list_display = ['title', 'is_active']
    list_editable = ['is_active']
    inlines = [LeadershipMemberInline, AboutGalleryInline]


@admin.register(LeadershipMember)
class LeadershipMemberAdmin(admin.ModelAdmin):
    list_display = ['position', 'about_page', 'display_order', 'is_active']
    list_editable = ['display_order', 'is_active']


@admin.register(AboutGallery)
class AboutGalleryAdmin(admin.ModelAdmin):
    list_display = ['about_page', 'display_order', 'is_active']
    list_editable = ['display_order', 'is_active']
