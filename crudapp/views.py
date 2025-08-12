from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Item

@login_required
def item_list(request):
    items = Item.objects.all()
    return render(request, 'crudapp/item_list.html', {'items': items})

@login_required
def item_create(request):
    if request.method == 'POST':
        Item.objects.create(
            name=request.POST['name'],
            description=request.POST['description']
        )
        return redirect('item_list')
    return render(request, 'crudapp/item_form.html')

@login_required
def item_update(request, pk):
    item = get_object_or_404(Item, pk=pk)
    if request.method == 'POST':
        item.name = request.POST['name']
        item.description = request.POST['description']
        item.save()
        return redirect('item_list')
    return render(request, 'crudapp/item_form.html', {'item': item})

@login_required
def item_delete(request, pk):
    item = get_object_or_404(Item, pk=pk)
    item.delete()
    return redirect('item_list')
