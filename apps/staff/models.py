from django.db import models

class Department(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class StaffProfile(models.Model):
    class Role(models.TextChoices):
        PRINCIPAL   = 'principal',   'Principal'
        VP          = 'vp',          'Vice Principal'
        TEACHER     = 'teacher',     'Teacher'
        SUPPORT     = 'support',     'Support Staff'

    full_name   = models.CharField(max_length=100)
    role        = models.CharField(max_length=20, choices=Role.choices, default=Role.TEACHER)
    department  = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True)
    subjects    = models.CharField(max_length=200, blank=True)
    photo       = models.ImageField(upload_to='uploads/staff_photos/', blank=True, null=True)
    email       = models.EmailField(blank=True)
    phone       = models.CharField(max_length=20, blank=True)
    bio         = models.TextField(blank=True)
    order       = models.PositiveIntegerField(default=0)
    is_active   = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', 'full_name']

    def __str__(self):
        return self.full_name