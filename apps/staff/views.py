from django.shortcuts import render
from .models import StaffProfile, Department

def staff_list(request):
    principal = StaffProfile.objects.filter(role='principal').first()
    vp = StaffProfile.objects.filter(role='vp').first()
    departments = Department.objects.all()
    staff = StaffProfile.objects.filter(role='teacher', is_active=True)
    return render(request, 'staff/staff_list.html', {
        'principal': principal,
        'vp': vp,
        'departments': departments,
        'staff': staff,
    })