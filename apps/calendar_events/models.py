from django.db import models

class CalendarEvent(models.Model):
    class Category(models.TextChoices):
        ACADEMIC = 'academic', 'Academic'
        EXAM     = 'exam',     'Exam'
        HOLIDAY  = 'holiday',  'Holiday'
        NATIONAL = 'national', 'National'
        CULTURAL = 'cultural', 'Cultural'
        SPORTS   = 'sports',   'Sports'

    title       = models.CharField(max_length=200)
    category    = models.CharField(max_length=20, choices=Category.choices)
    date        = models.DateField()
    end_date    = models.DateField(blank=True, null=True)
    description = models.TextField(blank=True)
    created_at  = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['date']

    def __str__(self):
        return self.title