from django.shortcuts import render, redirect, get_object_or_404
from .models import ServiceRecord
from .forms import ServiceRecordForm

def item_list(request):
    items = ServiceRecord.objects.all().order_by('-id')
    return render(request, 'vehicleapp/list.html', {'items': items})

def item_create(request):
    form = ServiceRecordForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('item_list')
    return render(request, 'vehicleapp/form.html', {'form': form, 'heading': 'Add ServiceRecord'})

def item_update(request, pk):
    item = get_object_or_404(ServiceRecord, pk=pk)
    form = ServiceRecordForm(request.POST or None, instance=item)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('item_list')
    return render(request, 'vehicleapp/form.html', {'form': form, 'heading': 'Update ServiceRecord'})

def item_delete(request, pk):
    item = get_object_or_404(ServiceRecord, pk=pk)
    if request.method == 'POST':
        item.delete()
        return redirect('item_list')
    return render(request, 'vehicleapp/confirm_delete.html', {'item': item})
