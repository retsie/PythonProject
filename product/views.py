from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Product, Category, Images


@login_required
def product_list(request):
    # products = Product.objects.prefetch_related('images').all()
    items = Product.objects.all()
    return render(request, 'product/product_list.html', {'items': items})

@login_required
def product_create(request):
    categories = Category.objects.all()
    if request.method == 'POST':
        Product.objects.create(
            name=request.POST['name'],
            description=request.POST['description'],
            price=request.POST['price'],
            quantity=request.POST['quantity'],
            sku=request.POST['sku'],
            category_id=int(request.POST['category']),
            user_id = request.user.id
        )
        return redirect('product_list')
    return render(request, 'product/product_form.html', {'categories': categories})

@login_required
def product_view(request, pk):
    product = get_object_or_404(Product, pk=pk)
    images = Images.objects.filter(product_id=pk, is_active=True)

    return render(request, 'product/product_view.html', {'product': product, 'images': images})

@login_required
def product_update(request, pk):
    item = get_object_or_404(Product, pk=pk)
    images = Images.objects.filter(product_id=pk, is_active=True)
    categories = Category.objects.all()

    if request.method == 'POST':
        item.name = request.POST['name']
        item.description = request.POST['description']
        item.price = request.POST['price']
        item.quantity = request.POST['quantity']
        item.sku = request.POST['sku']
        item.category_id = request.POST['category']
        item.user_id = request.user.id
        item.save()
        return redirect('product_list')
    return render(request, 'product/product_form.html', {'item': item, 'categories': categories, 'images': images})

@login_required
def product_delete(request, pk):
    item = get_object_or_404(Product, pk=pk)
    item.delete()
    return redirect('product_list')
