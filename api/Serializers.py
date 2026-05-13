from rest_framework import serializers
from .models.Task import City, Hotels, Resturants, Vehicals, Booktour, Customer, Booking




# City Serializer
class CitySerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['id', 'name']

# Hotels Serializer
class HotelsSerializer(serializers.ModelSerializer):
    city_name = serializers.CharField(source='city.name')

    class Meta:
        model = Hotels
        fields = ['id', 'hotel_name', 'hotel_address', 'hotel_image', 'hotel_detail', 'price','city_name']




class ResturantsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Resturants
        fields = '__all__'

class VehicalsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vehicals
        fields = '__all__'



class BooktourSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booktour
        fields = '__all__'



class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = '__all__'





class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = '__all__'


