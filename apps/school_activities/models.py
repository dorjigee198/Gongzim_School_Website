from django.db import models

class SchoolActivity(models.Model):
    class Category(models.TextChoices):
        SPORTS   = 'sports',   'Sports'
        CULTURAL = 'cultural', 'Cultural'
        ACADEMIC = 'academic', 'Academic'
        NATIONAL = 'national', 'National'

    title       = models.CharField(max_length=200)
    category    = models.CharField(max_length=20, choices=Category.choices)
    description = models.TextField()
    image       = models.ImageField(upload_to='uploads/activity_photos/', blank=True, null=True)
    date        = models.DateField()
    created_at  = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return self.title