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
    class FileType(models.TextChoices):
        PDF   = 'pdf',   'PDF'
        WORD  = 'word',  'Word'
        EXCEL = 'excel', 'Excel'
        IMAGE = 'image', 'Image'
        OTHER = 'other', 'Other'

    ICON_MAP  = {'pdf': 'bi-file-earmark-pdf-fill', 'word': 'bi-file-earmark-word-fill', 'excel': 'bi-file-earmark-excel-fill', 'image': 'bi-file-earmark-image-fill', 'other': 'bi-file-earmark-fill'}
    COLOR_MAP = {'pdf': 'red', 'word': 'blue', 'excel': 'green', 'image': 'purple', 'other': 'orange'}

    title     = models.CharField(max_length=200)
    file      = models.FileField(upload_to='uploads/downloads/')
    file_type = models.CharField(max_length=10, choices=FileType.choices, default=FileType.PDF)
    size      = models.CharField(max_length=20, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def icon(self):
        return self.ICON_MAP.get(self.file_type, 'bi-file-earmark-fill')

    @property
    def color(self):
        return self.COLOR_MAP.get(self.file_type, 'orange')

    @property
    def type_label(self):
        return self.get_file_type_display()

    def __str__(self):
        return self.title