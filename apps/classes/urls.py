from django.urls import path
from . import views

app_name = 'classes'

urlpatterns = [
    path('', views.class_list, name='class_list'),
    path('class-9/', views.class_detail, {'class_num': 9, 'sections': ['A', 'B'], 'type': 'sections'}, name='class_9'),
    path('class-10/', views.class_detail, {'class_num': 10, 'sections': ['A', 'B'], 'type': 'sections'}, name='class_10'),
    path('class-11/', views.class_detail, {'class_num': 11, 'sections': ['Science', 'Arts', 'Commerce'], 'type': 'streams'}, name='class_11'),
    path('class-12/', views.class_detail, {'class_num': 12, 'sections': ['Science', 'Arts', 'Commerce'], 'type': 'streams'}, name='class_12'),
]