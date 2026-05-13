"""
URL configuration for backend project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from tkinter.font import names

from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from django.views.decorators.csrf import csrf_exempt
from .views import city_list, cities_details, home, hotels_list, hotels_details, resturants_list, resturants_details, \
    vehicals_list, vehicals_details, HotelDetailView, Booktour_List, Booktour_Search, SessionCheck, LogoutView, Signup, \
    Login, addtocart, booknow, Booktour_Details

urlpatterns = [
    path('', home, name='home'),
    path('cities/', city_list, name='cities_list'),
    path('cities/<int:tid>/', cities_details, name='cities_details'),
    path('hotels/', hotels_list, name='hotels_list'),
    path('hotels/<int:tid>/', hotels_details, name='hotels_details'),
    path('resturants/', resturants_list, name='resturants_list'),
    path('resturants/<int:tid>/', resturants_details, name='resturants_details'),
    path('vehicals/', vehicals_list, name='vehicals_list'),
    path('vehicals/<int:tid>/', vehicals_details, name='vehicals_details'),
    path('hotels/<int:id>/', HotelDetailView.as_view(), name='hotel_detail'),
    path('booktours/', Booktour_List, name='booktour_list'),
    path('booktours/<int:id>/', Booktour_Details, name='booktour_details'),
    path('booktour/search/', Booktour_Search.as_view(), name='booktour_search'),
    path('signup/', Signup.as_view(), name='signup'),
    path('login/', csrf_exempt(Login)),
    path('sessioncheck/', SessionCheck, name='sessioncheck'),
    path('logout/', LogoutView, name='logout'),
    path('addtocart/', addtocart, name='addtocart'),
    path('booknow/', booknow, name='booknow'),


] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

