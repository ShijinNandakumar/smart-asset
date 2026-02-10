from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import UserProfile
from assets.models import Asset
from inventory.models import InventoryItem
from repairs.models import RepairTicket
from assignments.models import Assignment

@login_required
def dashboard(request):
    profile = UserProfile.objects.get(user=request.user)

    if profile.role == 'admin':
        return redirect('admin_dashboard')
    else:
        return redirect('employee_dashboard')
    
@login_required
@login_required
def admin_dashboard(request):
    asset_available = Asset.objects.filter(status='available').count()
    asset_assigned = Asset.objects.filter(status='assigned').count()
    asset_repair = Asset.objects.filter(status='repair').count()

    repair_open = RepairTicket.objects.filter(status='open').count()
    repair_progress = RepairTicket.objects.filter(status='progress').count()
    repair_closed = RepairTicket.objects.filter(status='closed').count()

    context = {
        'asset_count': Asset.objects.count(),
        'inventory_count': InventoryItem.objects.count(),
        'repair_count': repair_open,

        'asset_available': asset_available,
        'asset_assigned': asset_assigned,
        'asset_repair': asset_repair,

        'repair_open': repair_open,
        'repair_progress': repair_progress,
        'repair_closed': repair_closed,
    }

    return render(request, 'dashboard/admin_dashboard.html', context)


@login_required
def employee_dashboard(request):
    assignments = Assignment.objects.filter(employee=request.user)
    return render(request, 'dashboard/employee_dashboard.html', {
        'assignments': assignments
    })
