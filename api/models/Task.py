from django.db.models import Model
from django.db import models
from django.core.validators import MinValueValidator
from django.contrib.auth.hashers import make_password, check_password
from django.contrib.auth.models import User


class City(Model):
    name= models.CharField(max_length=100)

    def __str__(self):
        return f"{self.id} {self.name}"

    @staticmethod
    def get_all_categories():
        return City.objects.all()



class Hotels(Model):
    hotel_name = models.CharField(max_length=200)
    hotel_address = models.CharField(max_length=400)
    hotel_image = models.ImageField(upload_to="products/images", blank=True, null=True)
    hotel_detail = models.TextField(max_length=5000)
    price = models.IntegerField(default=0, validators=[MinValueValidator(0)])
    city = models.ForeignKey(City, on_delete=models.CASCADE)

    def __str__(self):
        return str(self.id) + " - " + self.hotel_name


    @staticmethod
    def get_all_hotels():
        return Hotels.objects.all()


@staticmethod
def get_hotels_by_cities(city_id):
    if city_id:
        return Hotels.objects.filter(city_id=city_id)  # Filter by city ID
    return Hotels.get_all_hotels()

    @staticmethod
    def search_Hotels(m_terms):
        return Hotels.objects.filter(name__icontains=m_terms)


class Resturants(Model):

    resturant_name = models.CharField(max_length=200)
    resturant_address = models.CharField(max_length=400)
    resturant_image = models.ImageField(upload_to="products/images", blank=True, null=True)
    resturant_detail = models.TextField(max_length=5000)
    price = models.IntegerField(  default=0, validators=[MinValueValidator(0)] )
    resturants_city = models.ForeignKey(City, on_delete=models.CASCADE)

    def __str__(self):
        return str(self.id) + " - " + self.resturant_name


    @staticmethod
    def get_all_resturants():
        return Resturants.objects.all()

    @staticmethod
    def get_resturants_by_cities(id):
        if id:
            return Resturants.objects.filter(name__contains=id)
        return Resturants.get_all_resturants()

    @staticmethod
    def search_resturant(m_terms):
        return Resturants.objects.filter(name__icontains=m_terms)


class Vehicals(Model):
    vehical_name= models.CharField(max_length=200)
    vehical_image = models.ImageField(upload_to="products/images", blank=True, null=True)
    price = models.IntegerField(default=0, validators=[MinValueValidator(0)])
    vehical_detail = models.TextField(max_length=200)

    def __str__(self):
        return str(self.id) + " - " + self.vehical_name


    @staticmethod
    def get_all_vehical():
        return Vehicals.objects.all()

    @staticmethod
    def get_vehical_by_name(id):
        if id:
            return Vehicals.objects.filter(name__contains=id)
        return Vehicals.get_all_vehical()

    @staticmethod
    def search_vehical(m_terms):
        return Vehicals.objects.filter(name__icontains=m_terms)


class Booktour(Model):
    tour_name = models.CharField(max_length=200)
    tour_days = models.IntegerField(validators=[MinValueValidator(0)])
    price = models.IntegerField(default=0, validators=[MinValueValidator(0)] )
    tour_image = models.ImageField(upload_to="products/images", blank=True, null=True)
    tour_detail = models.TextField(max_length=600)
    city=models.ForeignKey(City, related_name="tour", on_delete=models.CASCADE, null=True)

    def __str__(self):
        return str(self.id) + " - " + self.tour_name + " " + str(self.price)


    @staticmethod
    def get_all_booktour():
        return Booktour.objects.all()



    @staticmethod
    def search_booktour_by_city(city_name):
        return Booktour.objects.filter(city_name_icontains=city_name)



class Customer(models.Model):
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=200)
    phone = models.CharField(max_length=30)
    email = models.CharField(max_length=200, unique=True)
    passw = models.CharField(max_length=128)

    def __str__(self):
        return str(self.id) + " " + self.name + " " + self.email

    def save(self, *args, **kwargs):
        # Hash the password before saving
        self.passw = make_password(self.passw)
        super().save(*args, **kwargs)

    @staticmethod
    def get_customer_by_email(email):
        try:
            return Customer.objects.get(email=email)
        except Customer.DoesNotExist:
            return None




class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    hotel = models.ForeignKey(Hotels, null=True, blank=True, on_delete=models.SET_NULL)
    restaurant = models.ForeignKey(Resturants, null=True, blank=True, on_delete=models.SET_NULL)
    vehicle = models.ForeignKey(Vehicals, null=True, blank=True, on_delete=models.SET_NULL)
    tour = models.ForeignKey(Booktour, null=True, blank=True, on_delete=models.SET_NULL)
    date_booked = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=100, default='Pending')
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def calculate_total(self):
        total = 0
        if self.hotel:
            total += self.hotel.price
        if self.restaurant:
            total += self.restaurant.price
        if self.vehicle:
            total += self.vehicle.price
        if self.tour:
            total += self.tour.price
        self.total_amount = total
        self.save()

    def __str__(self):
        return f"Booking for {self.user.username} on {self.date_booked}"







