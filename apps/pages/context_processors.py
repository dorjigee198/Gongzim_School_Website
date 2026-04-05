import os
from django.conf import settings


def school_logo(request):
    """Finds the logo file in static/images/logo/ regardless of extension."""
    logo_dir = os.path.join(settings.STATICFILES_DIRS[0], 'images', 'logo')
    if os.path.isdir(logo_dir):
        for f in os.listdir(logo_dir):
            if os.path.splitext(f.lower())[1] in {'.jpg', '.jpeg', '.png', '.webp', '.svg'}:
                return {'school_logo_url': f'/static/images/logo/{f}'}
    return {'school_logo_url': None}
