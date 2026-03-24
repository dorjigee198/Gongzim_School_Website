from django.db import models
from apps.accounts.models import User

class Club(models.Model):
    name        = models.CharField(max_length=100)
    slug        = models.SlugField(unique=True)
    icon        = models.CharField(max_length=50, default='bi-star-fill')
    color       = models.CharField(max_length=20, default='orange')
    description = models.TextField()
    teacher     = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    members     = models.PositiveIntegerField(default=0)
    is_active   = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class ClubActivity(models.Model):
    club        = models.ForeignKey(Club, on_delete=models.CASCADE, related_name='activities')
    title       = models.CharField(max_length=200)
    content     = models.TextField()
    image       = models.ImageField(upload_to='uploads/club_photos/', blank=True, null=True)
    created_at  = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title