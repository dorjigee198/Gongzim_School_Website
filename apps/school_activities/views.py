from django.shortcuts import render, get_object_or_404
from .models import SchoolActivity

def activity_list(request):
    category_filter = request.GET.get('category', 'all')
    activities = SchoolActivity.objects.all()
    if category_filter and category_filter != 'all':
        activities = activities.filter(category=category_filter)
    return render(request, 'school_activities/activity_list.html', {
        'activities':      activities,
        'category_filter': category_filter,
    })

def activity_detail(request, pk):
    activity = get_object_or_404(SchoolActivity, pk=pk)
    return render(request, 'school_activities/activity_detail.html', {
        'activity': activity,
    })