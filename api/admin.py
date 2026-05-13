from django.contrib import admin
from .models.Task import City, Hotels, Resturants, Vehicals, Booktour, Customer, Booking

# Register your models here.

admin.site.register(City)
admin.site.register(Hotels)
admin.site.register(Resturants)
admin.site.register(Vehicals)
admin.site.register(Booktour)
admin.site.register(Customer)
admin.site.register(Booking)
