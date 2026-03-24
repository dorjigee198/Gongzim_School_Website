from django.shortcuts import render
from .models import CalendarEvent

def calendar(request):
    events = CalendarEvent.objects.all()
    return render(request, 'calendar_events/calendar.html', {'events': events})