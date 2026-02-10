from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from assets.models import Asset
from .models import Assignment
from datetime import date

@login_required
def assign_asset(request):
    if request.method == 'POST':
        asset_id = request.POST['asset']
        employee_id = request.POST['employee']

        asset = Asset.objects.get(id=asset_id)
        employee = User.objects.get(id=employee_id)

        Assignment.objects.create(
            asset=asset,
            employee=employee,
            date_assigned=date.today()
        )

        asset.status = 'assigned'
        asset.save()

        return redirect('admin_dashboard')

    assets = Asset.objects.filter(status='available')
    employees = User.objects.all()

    return render(request, 'assignments/assign_asset.html', {
        'assets': assets,
        'employees': employees
    })
