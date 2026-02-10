from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from assets.models import Asset
from .models import RepairTicket

@login_required
def raise_ticket(request):
    if request.method == 'POST':
        asset_id = request.POST['asset']
        issue = request.POST['issue']

        RepairTicket.objects.create(
            asset_id=asset_id,
            issue=issue,
            status='open',
            technician='Unassigned'
        )

        return redirect('employee_dashboard')

    assets = Asset.objects.filter(assignment__employee=request.user)

    return render(request, 'repairs/raise_ticket.html', {
        'assets': assets
    })
