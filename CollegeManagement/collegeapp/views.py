from django.shortcuts import render, redirect, get_object_or_404
from .models import Course
from .forms import CourseForm

def item_list(request):
    items = Course.objects.all().order_by('-id')
    return render(request, 'collegeapp/list.html', {'items': items})

def item_create(request):
    form = CourseForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('item_list')
    return render(request, 'collegeapp/form.html', {'form': form, 'heading': 'Add Course'})

def item_update(request, pk):
    item = get_object_or_404(Course, pk=pk)
    form = CourseForm(request.POST or None, instance=item)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('item_list')
    return render(request, 'collegeapp/form.html', {'form': form, 'heading': 'Update Course'})

def item_delete(request, pk):
    item = get_object_or_404(Course, pk=pk)
    if request.method == 'POST':
        item.delete()
        return redirect('item_list')
    return render(request, 'collegeapp/confirm_delete.html', {'item': item})
