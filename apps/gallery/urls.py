from django.urls import path
from . import views

app_name = 'gallery'

urlpatterns = [
    path('', views.gallery, name='gallery'),
    path('<int:pk>/', views.album_detail, name='album_detail'),
]