from django.db import models
from apps.accounts.models import User

class NewsPost(models.Model):
    class Category(models.TextChoices):
        ANNOUNCEMENT = 'announcement', 'Announcement'
        EVENT        = 'event',        'Event'
        ACADEMIC     = 'academic',     'Academic'

    title       = models.CharField(max_length=200)
    slug        = models.SlugField(unique=True)
    category    = models.CharField(max_length=20, choices=Category.choices, default=Category.ANNOUNCEMENT)
    content     = models.TextField()
    image       = models.ImageField(upload_to='uploads/news/', blank=True, null=True)
    author      = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    is_featured = models.BooleanField(default=False)
    created_at  = models.DateTimeField(auto_now_add=True)
    updated_at  = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title