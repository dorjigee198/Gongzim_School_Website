from django.shortcuts import render, get_object_or_404
from .models import NewsPost

def news_list(request):
    news = NewsPost.objects.all()
    featured = NewsPost.objects.filter(is_featured=True).first()
    return render(request, 'news/news_list.html', {
        'news': news,
        'featured': featured,
    })

def news_detail(request, slug):
    post = get_object_or_404(NewsPost, slug=slug)
    return render(request, 'news/news_detail.html', {'post': post})