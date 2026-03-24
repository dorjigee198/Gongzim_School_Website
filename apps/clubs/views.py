from django.shortcuts import render, get_object_or_404
from .models import Club, ClubActivity

def club_list(request):
    clubs = Club.objects.filter(is_active=True)
    return render(request, 'clubs/club_list.html', {'clubs': clubs})

def club_detail(request, slug):
    club = get_object_or_404(Club, slug=slug)
    activities = ClubActivity.objects.filter(club=club)[:6]
    return render(request, 'clubs/club_detail.html', {
        'club': club,
        'activities': activities,
    })