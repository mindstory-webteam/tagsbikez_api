"""
apps/about/models.py
AboutPage, LeadershipMember, AboutGallery
"""

from django.db import models


class AboutPage(models.Model):
    title = models.CharField(max_length=200)
    banner_image = models.ImageField(upload_to='about/banners/')
    description = models.TextField()
    is_active = models.BooleanField(default=False)

    class Meta:
        verbose_name = 'About Page'
        verbose_name_plural = 'About Pages'

    def __str__(self):
        return self.title


class LeadershipMember(models.Model):
    about_page = models.ForeignKey(
        AboutPage,
        on_delete=models.CASCADE,
        related_name='leadership'
    )
    image = models.ImageField(upload_to='about/leadership/')
    position = models.CharField(max_length=200)
    description = models.TextField()
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['display_order']
        verbose_name = 'Leadership Member'
        verbose_name_plural = 'Leadership Members'

    def __str__(self):
        return f"{self.position} (order {self.display_order})"


class AboutGallery(models.Model):
    about_page = models.ForeignKey(
        AboutPage,
        on_delete=models.CASCADE,
        related_name='gallery'
    )
    image = models.ImageField(upload_to='about/gallery/')
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['display_order']
        verbose_name = 'About Gallery Image'
        verbose_name_plural = 'About Gallery Images'

    def __str__(self):
        return f"Gallery #{self.display_order} — {self.about_page.title}"
