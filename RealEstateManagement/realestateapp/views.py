from django.shortcuts import render, redirect, get_object_or_404
from .models import Property
from .forms import PropertyForm

def item_list(request):
    items = Property.objects.all().order_by('-id')
    return render(request, 'realestateapp/list.html', {'items': items})

def item_create(request):
    form = PropertyForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('item_list')
    return render(request, 'realestateapp/form.html', {'form': form, 'heading': 'Add Property'})

def item_update(request, pk):
    item = get_object_or_404(Property, pk=pk)
    form = PropertyForm(request.POST or None, instance=item)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('item_list')
    return render(request, 'realestateapp/form.html', {'form': form, 'heading': 'Update Property'})

def item_delete(request, pk):
    item = get_object_or_404(Property, pk=pk)
    if request.method == 'POST':
        item.delete()
        return redirect('item_list')
    return render(request, 'realestateapp/confirm_delete.html', {'item': item})
