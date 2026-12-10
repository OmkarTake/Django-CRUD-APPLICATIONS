from django.shortcuts import render, redirect, get_object_or_404
from .models import Book
from .forms import BookForm

def item_list(request):
    items = Book.objects.all().order_by('-id')
    return render(request, 'libraryapp/list.html', {'items': items})

def item_create(request):
    form = BookForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('item_list')
    return render(request, 'libraryapp/form.html', {'form': form, 'heading': 'Add Book'})

def item_update(request, pk):
    item = get_object_or_404(Book, pk=pk)
    form = BookForm(request.POST or None, instance=item)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('item_list')
    return render(request, 'libraryapp/form.html', {'form': form, 'heading': 'Update Book'})

def item_delete(request, pk):
    item = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        item.delete()
        return redirect('item_list')
    return render(request, 'libraryapp/confirm_delete.html', {'item': item})
