from django.shortcuts import render
from .models import Tender, Download

def tender_list(request):
    status_filter = request.GET.get('status', 'all')
    tenders = Tender.objects.all()
    if status_filter in ('open', 'closed'):
        tenders = tenders.filter(status=status_filter)
    downloads = Download.objects.all()
    return render(request, 'tenders/tender_list.html', {
        'tenders':       tenders,
        'downloads':     downloads,
        'status_filter': status_filter,
    })