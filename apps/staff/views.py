from django.shortcuts import render, get_object_or_404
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

def staff_detail(request, pk):
    member = get_object_or_404(StaffProfile, pk=pk, is_active=True)
    return render(request, 'staff/staff_detail.html', {'member': member})