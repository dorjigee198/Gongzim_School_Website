from django.shortcuts import render, get_object_or_404
from .models import Album, Photo

def gallery(request):
    category_filter = request.GET.get('category', 'all')
    albums = Album.objects.all()
    if category_filter and category_filter != 'all':
        albums = albums.filter(category__iexact=category_filter)
    return render(request, 'gallery/gallery.html', {
        'albums': albums,
        'category_filter': category_filter,
    })

def album_detail(request, pk):
    album = get_object_or_404(Album, pk=pk)
    photos = album.photos.all()
    return render(request, 'gallery/album_detail.html', {
        'album': album,
        'photos': photos,
    })