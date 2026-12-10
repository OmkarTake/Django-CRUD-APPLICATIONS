from django.shortcuts import render, redirect, get_object_or_404
from .models import Patient
from .forms import PatientForm

def item_list(request):
    items = Patient.objects.all().order_by('-id')
    return render(request, 'hospitalapp/list.html', {'items': items})

def item_create(request):
    form = PatientForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('item_list')
    return render(request, 'hospitalapp/form.html', {'form': form, 'heading': 'Add Patient'})

def item_update(request, pk):
    item = get_object_or_404(Patient, pk=pk)
    form = PatientForm(request.POST or None, instance=item)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('item_list')
    return render(request, 'hospitalapp/form.html', {'form': form, 'heading': 'Update Patient'})

def item_delete(request, pk):
    item = get_object_or_404(Patient, pk=pk)
    if request.method == 'POST':
        item.delete()
        return redirect('item_list')
    return render(request, 'hospitalapp/confirm_delete.html', {'item': item})
