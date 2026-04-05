from django.urls import path
from . import views

app_name = 'classes'

urlpatterns = [
    path('', views.class_list, name='class_list'),
    path('class-9/',  views.class_detail, {'class_num': 9,  'sections': ['A', 'B'],                        'type': 'sections'}, name='class_9'),
    path('class-10/', views.class_detail, {'class_num': 10, 'sections': ['A', 'B'],                        'type': 'sections'}, name='class_10'),
    path('class-11/', views.class_detail, {'class_num': 11, 'sections': ['Science', 'Arts', 'Commerce'],   'type': 'streams'},  name='class_11'),
    path('class-12/', views.class_detail, {'class_num': 12, 'sections': ['Science', 'Arts', 'Commerce'],   'type': 'streams'},  name='class_12'),

    # Class teacher management
    path('manage/<int:class_page_id>/',                                         views.manage_class,    name='manage_class'),
    path('manage/<int:class_page_id>/notice/add/',                              views.notice_add,      name='notice_add'),
    path('manage/<int:class_page_id>/notice/<int:notice_id>/delete/',           views.notice_delete,   name='notice_delete'),
    path('manage/<int:class_page_id>/topper/add/',                              views.topper_add,      name='topper_add'),
    path('manage/<int:class_page_id>/topper/<int:topper_id>/delete/',           views.topper_delete,   name='topper_delete'),
    path('manage/<int:class_page_id>/activity/add/',                            views.activity_add,    name='activity_add'),
    path('manage/<int:class_page_id>/activity/<int:activity_id>/delete/',       views.activity_delete, name='activity_delete'),
]
