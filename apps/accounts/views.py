from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from apps.classes.models import ClassPage
from apps.clubs.models import Club, ClubActivity
from apps.news.models import NewsPost
from apps.staff.models import StaffProfile

@login_required
def dashboard(request):
    user = request.user
    if user.role == 'admin':
        return redirect('/admin/')

    if user.role == 'class_teacher':
        teacher_classes = ClassPage.objects.filter(teacher=user)
        context = {
            'user': user,
            'dashboard_title': 'Class Teacher Dashboard',
            'assigned_classes': teacher_classes.count(),
            'class_pages': ClassPage.objects.count(),
            'recent_announcements': NewsPost.objects.filter(category=NewsPost.Category.ANNOUNCEMENT)[:4],
            'teacher_classes': teacher_classes,
        }
        return render(request, 'accounts/dashboard_class_teacher.html', context)

    if user.role == 'club_teacher':
        assigned_clubs = Club.objects.filter(teacher=user)
        club_updates = ClubActivity.objects.filter(club__in=assigned_clubs)[:4]
        context = {
            'user': user,
            'dashboard_title': 'Club Teacher Dashboard',
            'assigned_clubs': assigned_clubs.count(),
            'active_clubs': Club.objects.filter(is_active=True).count(),
            'assigned_clubs_list': assigned_clubs,
            'club_updates': club_updates,
        }
        return render(request, 'accounts/dashboard_club_teacher.html', context)

    staff_count = StaffProfile.objects.filter(role=StaffProfile.Role.TEACHER, is_active=True).count()
    department_count = StaffProfile.objects.values('department').distinct().count()
    recent_news = NewsPost.objects.all()[:4]
    context = {
        'user': user,
        'dashboard_title': 'Staff Dashboard',
        'staff_count': staff_count,
        'department_count': department_count,
        'recent_news': recent_news,
    }
    return render(request, 'accounts/dashboard_staff.html', context)