from django.db import models
from apps.accounts.models import User

class ClassPage(models.Model):
    CLASS_CHOICES = [(9,'Class 9'),(10,'Class 10'),(11,'Class 11'),(12,'Class 12')]
    SECTION_CHOICES = [
        ('A','Section A'),('B','Section B'),
        ('Science','Science'),('Arts','Arts'),('Commerce','Commerce'),
    ]

    class_number  = models.IntegerField(choices=CLASS_CHOICES)
    section       = models.CharField(max_length=10, choices=SECTION_CHOICES)
    teacher       = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    description   = models.TextField(blank=True)
    created_at    = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ['class_number', 'section']
        ordering = ['class_number', 'section']

    def __str__(self):
        return f'Class {self.class_number} – {self.section}'


class ClassActivity(models.Model):
    class_page  = models.ForeignKey(ClassPage, on_delete=models.CASCADE, related_name='activities')
    title       = models.CharField(max_length=200)
    content     = models.TextField()
    image       = models.ImageField(upload_to='uploads/class_photos/', blank=True, null=True)
    created_at  = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title


class WeeklyTopper(models.Model):
    class_page  = models.ForeignKey(ClassPage, on_delete=models.CASCADE, related_name='toppers')
    student_name= models.CharField(max_length=100)
    subject     = models.CharField(max_length=100)
    score       = models.CharField(max_length=20)
    week        = models.DateField()
    rank        = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ['rank']

    def __str__(self):
        return f'{self.student_name} – {self.subject}'


class ClassNotice(models.Model):
    class_page  = models.ForeignKey(ClassPage, on_delete=models.CASCADE, related_name='notices')
    title       = models.CharField(max_length=200)
    content     = models.TextField(blank=True)
    created_at  = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title