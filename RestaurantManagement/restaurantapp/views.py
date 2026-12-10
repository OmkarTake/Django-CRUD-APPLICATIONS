from django.shortcuts import render, redirect, get_object_or_404
from .models import MenuItem
from .forms import MenuItemForm

def item_list(request):
    items = MenuItem.objects.all().order_by('-id')
    return render(request, 'restaurantapp/list.html', {'items': items})

def item_create(request):
    form = MenuItemForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('item_list')
    return render(request, 'restaurantapp/form.html', {'form': form, 'heading': 'Add MenuItem'})

def item_update(request, pk):
    item = get_object_or_404(MenuItem, pk=pk)
    form = MenuItemForm(request.POST or None, instance=item)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('item_list')
    return render(request, 'restaurantapp/form.html', {'form': form, 'heading': 'Update MenuItem'})

def item_delete(request, pk):
    item = get_object_or_404(MenuItem, pk=pk)
    if request.method == 'POST':
        item.delete()
        return redirect('item_list')
    return render(request, 'restaurantapp/confirm_delete.html', {'item': item})
