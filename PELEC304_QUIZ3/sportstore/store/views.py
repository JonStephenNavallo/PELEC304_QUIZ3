from django.shortcuts import render
from .models import Product

def home(request):
    featured_products = Product.objects.filter(is_featured=True)
    
    context = {
        'featured_products': featured_products
    }
    return render(request, 'store/index.html', context)