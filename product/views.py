from django.shortcuts import render, get_object_or_404
from .models import Product


def products_list(request):
    products = Product.objects.all()
    return render(request, "products_list.html", {"products": products})


def quotation_details(request, pk):
    quotation = get_object_or_404(Quotation, id=pk)
    return render(request, "quotation_details.html", {"product": quotation})