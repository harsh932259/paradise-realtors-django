from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Property

def home(request):
    query = request.GET.get('q')
    if query:
        query = query.strip()
        properties = Property.objects.filter(
            Q(title__icontains=query) | Q(location__icontains=query)
        )
    else:
        properties = Property.objects.all()
    return render(request, 'index.html', {'properties': properties})

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')

def rent_list(request):
    properties = Property.objects.filter(is_for_rent=True)
    query = request.GET.get('q')
    if query:
        query = query.strip()
        properties = properties.filter(Q(title__icontains=query) | Q(location__icontains=query))
    return render(request, 'rent.html', {'properties': properties})

def sale_list(request):
    properties = Property.objects.filter(is_for_sale=True)
    query = request.GET.get('q')
    if query:
        query = query.strip()
        properties = properties.filter(Q(title__icontains=query) | Q(location__icontains=query))
    return render(request, 'sale.html', {'properties': properties})

def plot_list(request):
    properties = Property.objects.filter(is_plot=True)
    query = request.GET.get('q')
    if query:
        query = query.strip()
        properties = properties.filter(Q(title__icontains=query) | Q(location__icontains=query))
    return render(request, 'plot.html', {'properties': properties})

def property_detail(request, pk):
    property = get_object_or_404(Property, pk=pk)
    return render(request, 'property_detail.html', {'property': property})