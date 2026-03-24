from django.shortcuts import render
from .models import Tender, Download

def tender_list(request):
    tenders   = Tender.objects.all()
    downloads = Download.objects.all()
    return render(request, 'tenders/tender_list.html', {
        'tenders':   tenders,
        'downloads': downloads,
    })