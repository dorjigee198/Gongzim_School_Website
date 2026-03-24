from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('apps.pages.urls')),
    path('accounts/', include('apps.accounts.urls')),
    path('staff/', include('apps.staff.urls')),
    path('classes/', include('apps.classes.urls')),
    path('clubs/', include('apps.clubs.urls')),
    path('activities/', include('apps.school_activities.urls')),
    path('news/', include('apps.news.urls')),
    path('gallery/', include('apps.gallery.urls')),
    path('tenders/', include('apps.tenders.urls')),
    path('calendar/', include('apps.calendar_events.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)