from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentForm

def item_list(request):
    items = Student.objects.all().order_by('-id')
    return render(request, 'studentapp/list.html', {'items': items})

def item_create(request):
    form = StudentForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('item_list')
    return render(request, 'studentapp/form.html', {'form': form, 'heading': 'Add Student'})

def item_update(request, pk):
    item = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST or None, instance=item)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('item_list')
    return render(request, 'studentapp/form.html', {'form': form, 'heading': 'Update Student'})

def item_delete(request, pk):
    item = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        item.delete()
        return redirect('item_list')
    return render(request, 'studentapp/confirm_delete.html', {'item': item})
