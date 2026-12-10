from django.shortcuts import render, redirect, get_object_or_404
from .models import Product
from .forms import ProductForm

def item_list(request):
    items = Product.objects.all().order_by('-id')
    return render(request, 'shoppingapp/list.html', {'items': items})

def item_create(request):
    form = ProductForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('item_list')
    return render(request, 'shoppingapp/form.html', {'form': form, 'heading': 'Add Product'})

def item_update(request, pk):
    item = get_object_or_404(Product, pk=pk)
    form = ProductForm(request.POST or None, instance=item)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('item_list')
    return render(request, 'shoppingapp/form.html', {'form': form, 'heading': 'Update Product'})

def item_delete(request, pk):
    item = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        item.delete()
        return redirect('item_list')
    return render(request, 'shoppingapp/confirm_delete.html', {'item': item})
