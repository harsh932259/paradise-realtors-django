from django.contrib import admin
from django.urls import path
from properties import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('rent/', views.rent_list, name='rent'),
    path('sale/', views.sale_list, name='sale'),
    path('plot/', views.plot_list, name='plot'),
    path('property/<int:pk>/', views.property_detail, name='property_detail'),
]

from django.conf import settings
from django.conf.urls.static import static

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)