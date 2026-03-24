from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

@login_required
def dashboard(request):
    user = request.user
    if user.role == 'admin':
        return redirect('/admin/')
    elif user.role == 'class_teacher':
        return render(request, 'accounts/dashboard_class_teacher.html')
    elif user.role == 'club_teacher':
        return render(request, 'accounts/dashboard_club_teacher.html')
    else:
        return render(request, 'accounts/dashboard_staff.html')