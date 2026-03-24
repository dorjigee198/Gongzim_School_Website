from django.db import models

class Album(models.Model):
    title       = models.CharField(max_length=200)
    category    = models.CharField(max_length=50)
    cover_color = models.CharField(max_length=20, default='green')
    date        = models.DateField()
    created_at  = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Photo(models.Model):
    album   = models.ForeignKey(Album, on_delete=models.CASCADE, related_name='photos')
    image   = models.ImageField(upload_to='uploads/gallery/')
    caption = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return f'Photo in {self.album.title}'