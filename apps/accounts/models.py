from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    class Role(models.TextChoices):
        ADMIN           = 'admin',          'Admin'
        CLASS_TEACHER   = 'class_teacher',  'Class Teacher'
        CLUB_TEACHER    = 'club_teacher',   'Club Teacher'
        STAFF           = 'staff',          'Staff'

    role            = models.CharField(
                        max_length=20,
                        choices=Role.choices,
                        default=Role.STAFF
                      )
    profile_photo   = models.ImageField(
                        upload_to='uploads/staff_photos/',
                        blank=True,
                        null=True
                      )
    phone           = models.CharField(max_length=20, blank=True)
    bio             = models.TextField(blank=True)

    def is_admin(self):
        return self.role == self.Role.ADMIN

    def is_class_teacher(self):
        return self.role == self.Role.CLASS_TEACHER

    def is_club_teacher(self):
        return self.role == self.Role.CLUB_TEACHER

    def __str__(self):
        return f"{self.get_full_name()} ({self.get_role_display()})"