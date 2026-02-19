"""
URL configuration for deliver project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('deliver/', include('deliver.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static
from customer.views import base, About, Order, OrderConfirmation, OrderPayConfirmation, Menu, MenuSearch
# from restaurant import views as user_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('allauth.urls')), 
    path('restaurant/', include('restaurant.urls')),
    path('login/', auth_views.LoginView.as_view(template_name='restaurant/login.html'), name='login'), 
    path('logout/', auth_views.LogoutView.as_view(template_name='restaurant/logout.html'), name='logout'),  
    path('', base.as_view(),name='base'),
    path('about/', About.as_view(), name='about'),
    path('menu/', Menu.as_view(), name='menu'),
    path('menu/search/', MenuSearch.as_view(), name ='menu-search'),
    path('order/', Order.as_view(), name ='order'),
    path('order-confirmation/<int:pk>', OrderConfirmation.as_view(),name = 'order-confirmation'),
    path('payment-confirmation/', OrderPayConfirmation.as_view(), name = 'payment-confirmation')

] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)