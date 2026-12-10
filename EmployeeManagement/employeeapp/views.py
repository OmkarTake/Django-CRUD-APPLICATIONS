from django.shortcuts import render, redirect, get_object_or_404
from .models import Employee
from .forms import EmployeeForm

def item_list(request):
    items = Employee.objects.all().order_by('-id')
    return render(request, 'employeeapp/list.html', {'items': items})

def item_create(request):
    form = EmployeeForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('item_list')
    return render(request, 'employeeapp/form.html', {'form': form, 'heading': 'Add Employee'})

def item_update(request, pk):
    item = get_object_or_404(Employee, pk=pk)
    form = EmployeeForm(request.POST or None, instance=item)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('item_list')
    return render(request, 'employeeapp/form.html', {'form': form, 'heading': 'Update Employee'})

def item_delete(request, pk):
    item = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        item.delete()
        return redirect('item_list')
    return render(request, 'employeeapp/confirm_delete.html', {'item': item})
