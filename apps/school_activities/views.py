from django.shortcuts import render
from .models import SchoolActivity

def activity_list(request):
    activities = SchoolActivity.objects.all()
    return render(request, 'school_activities/activity_list.html', {
        'activities': activities
    })