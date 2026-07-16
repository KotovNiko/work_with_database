from django.shortcuts import render
from .models import Phone

def show_catalog(request):
    sort_mapping = {
        'name_asc': 'name',  # А–Я
        'price_asc': 'price',  # Дешёвые → Дорогие
        'price_desc': '-price',  # Дорогие → Дешёвые
    }
    sort_param = request.GET.get('sort', 'name_asc')
    order_by_field = sort_mapping.get(sort_param, 'name')
    phones = Phone.objects.all().order_by(order_by_field)
    template = 'catalog.html'
    context = {
        'phones': phones,
        'current_sort': sort_param,
    }
    return render(request, template, context)


def show_product(request, slug):
    phone = Phone.objects.get(slug=slug)
    template = 'product.html'
    context = {'phone': phone}
    return render(request, template, context)
