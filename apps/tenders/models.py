from django.db import models

class Tender(models.Model):
    class Status(models.TextChoices):
        OPEN   = 'open',   'Open'
        CLOSED = 'closed', 'Closed'

    title       = models.CharField(max_length=200)
    ref_number  = models.CharField(max_length=50)
    category    = models.CharField(max_length=50)
    description = models.TextField(blank=True)
    document    = models.FileField(upload_to='uploads/tender_docs/', blank=True, null=True)
    status      = models.CharField(max_length=10, choices=Status.choices, default=Status.OPEN)
    published   = models.DateField()
    deadline    = models.DateField()
    created_at  = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-published']

    def __str__(self):
        return self.title


class Download(models.Model):
    title   = models.CharField(max_length=200)
    file    = models.FileField(upload_to='uploads/tender_docs/')
    size    = models.CharField(max_length=20, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title