from django.shortcuts import render
from .models import Products

# Create your views here.

def home (request):
    # products = Products.objects.all()

    q = request.GET.get ('q')

    if q:
        products = Products.objects.filter (name__icontains=q)
    else:
         products = Products.objects.all()

    return render (request, "index.html", {"products":products})