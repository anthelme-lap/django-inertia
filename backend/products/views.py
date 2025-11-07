from django.shortcuts import get_object_or_404, redirect
from django.db.models import Sum
from inertia import render as inertia_render
import json
from .models import Product


def dashboard(request):
    """Affiche le tableau de bord avec les statistiques"""
    products = Product.objects.all()
    total_products = products.count()
    total_stock = products.aggregate(Sum('stock'))['stock__sum'] or 0
    low_stock = products.filter(stock__lte=10, stock__gt=0).count()
    out_of_stock = products.filter(stock=0).count()

    return inertia_render(request, 'Dashboard', {
        'stats': {
            'total_products': total_products,
            'total_stock': total_stock,
            'low_stock': low_stock,
            'out_of_stock': out_of_stock,
        }
    })


def product_list(request):
    """Liste tous les produits"""
    products = Product.objects.all()
    return inertia_render(request, 'ProductList', {
        'products': [
            {
                'id': p.id,
                'name': p.name,
                'description': p.description,
                'price': str(p.price),
                'stock': p.stock,
            }
            for p in products
        ]
    })


def product_create(request):
    """Affiche le formulaire de création ou traite la création"""
    if request.method == 'POST':
        errors = {}
        
        data = json.loads(request.body)
        if not data.get('name'):  
            errors['name'] = "Le nom du produit est requis."
        if not data.get('description'): 
            errors['description'] = "La description est requise."   
        if not data.get('price'):  
            errors['price'] = "Le prix est requis." 
        if errors:  
            return inertia_render(request, 'ProductAdd', {'errors': errors, 'form': data})      
          
        product = Product.objects.create(
            name=data.get('name'),
            description=data.get('description'),
            price=data.get('price'),
            stock=data.get('stock', 0),
        )
        return redirect('product_list')

    return inertia_render(request, 'ProductAdd', {})


def product_edit(request, pk):
    """Affiche le formulaire d'édition ou traite la modification"""
    product = get_object_or_404(Product, pk=pk)

    if request.method == 'POST':
        data = json.loads(request.body)
        product.name = data.get('name')
        product.description = data.get('description')
        product.price = data.get('price')
        product.stock = data.get('stock', 0)
        product.save()
        return redirect('product_list')

    return inertia_render(request, 'ProductEdit', {
        'product': {
            'id': product.id,
            'name': product.name,
            'description': product.description,
            'price': str(product.price),
            'stock': product.stock,
        }
    })


def product_delete(request, pk):
    """Supprime un produit"""
    if request.method == 'POST':
        product = get_object_or_404(Product, pk=pk)
        product.delete()
    return redirect('product_list')
