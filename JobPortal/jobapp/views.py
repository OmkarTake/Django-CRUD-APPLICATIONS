from django.shortcuts import render, redirect, get_object_or_404
from .models import Job
from .forms import JobForm

def item_list(request):
    items = Job.objects.all().order_by('-id')
    return render(request, 'jobapp/list.html', {'items': items})

def item_create(request):
    form = JobForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('item_list')
    return render(request, 'jobapp/form.html', {'form': form, 'heading': 'Add Job'})

def item_update(request, pk):
    item = get_object_or_404(Job, pk=pk)
    form = JobForm(request.POST or None, instance=item)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('item_list')
    return render(request, 'jobapp/form.html', {'form': form, 'heading': 'Update Job'})

def item_delete(request, pk):
    item = get_object_or_404(Job, pk=pk)
    if request.method == 'POST':
        item.delete()
        return redirect('item_list')
    return render(request, 'jobapp/confirm_delete.html', {'item': item})
