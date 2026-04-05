from django.shortcuts import render
from .models import CalendarEvent

CATEGORY_ICONS = {
    'academic': 'bi-book-fill',
    'exam':     'bi-pencil-fill',
    'holiday':  'bi-sun-fill',
    'national': 'bi-flag-fill',
    'cultural': 'bi-music-note-beamed',
    'sports':   'bi-trophy-fill',
}

def calendar(request):
    category_filter = request.GET.get('category', 'all')
    events = CalendarEvent.objects.all()
    if category_filter and category_filter != 'all':
        events = events.filter(category=category_filter)

    # Attach icon to each event
    events_with_icons = []
    for event in events:
        events_with_icons.append({
            'event': event,
            'icon': CATEGORY_ICONS.get(event.category, 'bi-calendar-event-fill'),
        })

    # National holidays from DB (category=holiday or national)
    holidays = CalendarEvent.objects.filter(category='holiday').order_by('date')

    return render(request, 'calendar_events/calendar.html', {
        'events_with_icons': events_with_icons,
        'holidays':          holidays,
        'category_filter':   category_filter,
    })