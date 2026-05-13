
import json
from rest_framework.permissions import IsAuthenticated
from django.http import JsonResponse
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from .Serializers import CitySerializer, HotelsSerializer, ResturantsSerializer, VehicalsSerializer, BooktourSerializer
from .models.Task import Hotels, City, Vehicals, Resturants, Booktour, Customer, Booking
from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth.hashers import check_password
from django.middleware.csrf import get_token
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required
import datetime


# City List View
@api_view(["GET", "POST"])
def city_list(request):
    if request.method == "GET":
        cities = City.objects.all()
        c_serializer = CitySerializer(cities, many=True)
        return Response(c_serializer.data)
    elif request.method == "POST":
        c_serializer = CitySerializer(data=request.data)
        if c_serializer.is_valid():
            c_serializer.save()
            return Response(c_serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(c_serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# City Details View
@api_view(["GET", "DELETE"])
def cities_details(request, tid):
    try:
        c_city = City.objects.get(pk=tid)
    except City.DoesNotExist:
        return Response("This city name is not available", status=status.HTTP_404_NOT_FOUND)

    if request.method == "GET":
        c_serializer = CitySerializer(c_city)
        return Response(c_serializer.data)

    elif request.method == "DELETE":
        c_city.delete()
        return Response("Item deleted.")


@api_view(["GET"])
def hotels_list(request):
    city_id = request.GET.get('city_id', None)
    if city_id:
        hotels = Hotels.objects.filter(city_id=city_id)
    else:
        hotels = Hotels.objects.all()

    hotels_data = [
        {
            "id": hotel.id,
            "hotel_name": hotel.hotel_name,
            "hotel_address": hotel.hotel_address,
            "price": hotel.price,
            "hotel_image": hotel.hotel_image.url if hotel.hotel_image else "",
            "city_id": hotel.city.id,

        }
        for hotel in hotels
    ]
    return JsonResponse(hotels_data, safe=False)



@api_view(["GET", "DELETE"])
def hotels_details(request, tid):
    try:
        h_hotels = Hotels.objects.get(pk=tid)
    except Hotels.DoesNotExist:
        return Response({"message": "This hotel does not exist."}, status=status.HTTP_404_NOT_FOUND)

    if request.method == "GET":
        h_serializer = HotelsSerializer(h_hotels)
        return Response(h_serializer.data)

    elif request.method == "DELETE":
        h_hotels.delete()
        return Response({"message": "Hotel deleted successfully."}, status=status.HTTP_204_NO_CONTENT)



# Restaurants List View with city filter
@api_view(["GET", "POST"])
def resturants_list(request):
    if request.method == "GET":
        city_id = request.query_params.get('city_id', None)

        if city_id:
            resturants = Resturants.objects.filter(resturants_city__id=city_id)
        else:
            resturants = Resturants.objects.all()

        r_serializer = ResturantsSerializer(resturants, many=True)
        return Response(r_serializer.data)
    elif request.method == "POST":
        r_serializer = ResturantsSerializer(data=request.data)
        if r_serializer.is_valid():
            r_serializer.save()
            return Response(r_serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(r_serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Restaurant Details View
@api_view(["GET", "DELETE"])
def resturants_details(request, tid):
    try:
        r_resturants = Resturants.objects.get(pk=tid)
    except Resturants.DoesNotExist:
        return Response("This Restaurant name is not available", status=status.HTTP_404_NOT_FOUND)

    if request.method == "GET":
        r_serializer = ResturantsSerializer(r_resturants)
        return Response(r_serializer.data)

    elif request.method == "DELETE":
        r_resturants.delete()
        return Response("Item deleted.")


# Vehicles List View
@api_view(["GET", "POST"])
def vehicals_list(request):
    if request.method == "GET":
        vehicals = Vehicals.objects.all()
        v_serializer = VehicalsSerializer(vehicals, many=True)
        return Response(v_serializer.data)
    elif request.method == "POST":
        v_serializer = VehicalsSerializer(data=request.data)
        if v_serializer.is_valid():
            v_serializer.save()
            return Response(v_serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(v_serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Vehicle Details View
@api_view(["GET", "DELETE"])
def vehicals_details(request, tid):
    try:
        v_vehicals = Vehicals.objects.get(pk=tid)
    except Vehicals.DoesNotExist:
        return Response("This Vehicle is not available right now", status=status.HTTP_404_NOT_FOUND)

    if request.method == "GET":
        v_serializer = VehicalsSerializer(v_vehicals)
        return Response(v_serializer.data)

    elif request.method == "DELETE":
        v_vehicals.delete()
        return Response("Item deleted.")


class HotelDetailView(APIView):
    def get(self, request, id, *args, **kwargs):
        hotel = get_object_or_404(Hotels, id=id)
        serializer = HotelsSerializer(hotel)
        return Response(serializer.data)



@api_view(["GET", "POST"])
def Booktour_List(request):
    if request.method == "GET":
        booktour = Booktour.objects.all()
        b_serializer = BooktourSerializer(booktour, many=True)
        return Response(b_serializer.data)
    elif request.method == "POST":
        b_serializer = BooktourSerializer(data=request.data)
        if b_serializer.is_valid():
            b_serializer.save()
            return Response(b_serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(b_serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET", "DELETE"])
def Booktour_Details(request, id):
    try:
        b_booktour = Booktour.objects.get(pk=id)
    except Booktour.DoesNotExist:
        return Response("This Tour is not available for booking right now", status=status.HTTP_404_NOT_FOUND)

    if request.method == "GET":
        b_booktour = BooktourSerializer(b_booktour)
        return Response(b_booktour.data)

    elif request.method == "DELETE":
        b_booktour.delete()
        return Response("Item deleted.")











class Booktour_Search(APIView):
    def get(self, request):
        city_name = request.query_params.get('city', None)
        if city_name:
            tour = Booktour.objects.filter(city__city_name__icontains=city_name)
        else:
            tours = Booktour.objects.all()
        serializer = BooktourSerializer(tours, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)



@api_view(['POST'])
def LogoutView(request):
    request.session.flush()
    return Response({"message": "Logged out successfully"}, status=status.HTTP_200_OK)


@api_view(['GET'])
def SessionCheck(request):
    if 'user_id' in request.session:
        return JsonResponse({
            "logged_in": True,
            "user_id": request.session['user_id'],
            "username": request.session.get('user_name', '')
        }, status=200)
    return JsonResponse({"logged_in": False}, status=200)



# Sign-up view
@method_decorator(csrf_exempt, name='dispatch')
class Signup(APIView):
    def post(self, request):
        data = request.data
        name = data.get('name')
        address = data.get('address')
        phone = data.get('phone')
        email = data.get('email')
        password = data.get('password')

        if Customer.objects.filter(email=email).exists():
            return Response({"detail": "Email already exists."}, status=status.HTTP_400_BAD_REQUEST)

        try:
            customer = Customer(
                name=name,
                address=address,
                phone=phone,
                email=email,
                passw=password
            )
            customer.save()
            return Response({"message": "Sign-up successful!"}, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


# Home view
@csrf_exempt
@api_view(['GET'])
def home(request):
    user_id = request.session.get('user_id', None)
    if user_id:
        customer = Customer.objects.get(id=user_id)
        return Response({"message": f"Welcome {customer.name}!"}, status=200)
    else:
        return Response({"detail": "Not logged in."}, status=403)


@api_view(['GET'])
def home(request):
    user_id = request.session.get('user_id', None)
    if user_id:
        customer = Customer.objects.get(id=user_id)
        return Response({"message": f"Welcome {customer.name}!"}, status=200)
    else:
        return Response({"detail": "Not logged in."}, status=403)


@api_view(['GET'])
def home(request):
    user_id = request.session.get('user_id', None)
    if user_id:
        customer = Customer.objects.get(id=user_id)
        return Response({"message": f"Welcome {customer.name}!"}, status=200)
    else:
        return Response({"detail": "Not logged in."}, status=403)


def csrf_view(request):
    return JsonResponse({'csrfToken': get_token(request)})


@api_view(['GET'])
def get_csrf_token(request):
    csrf_token = get_token(request)
    return Response({"csrfToken": csrf_token})


@csrf_exempt
def Login(request):
    if request.method == "POST":
        data = json.loads(request.body)
        email = data.get("email")
        password = data.get("password")

        if not email or not password:
            return JsonResponse({"detail": "Email and password are required."}, status=400)

        customer = Customer.get_customer_by_email(email)
        if customer and check_password(password, customer.passw):
            request.session['user_id'] = customer.id
            request.session['user_name'] = customer.name  # Optional for easier access
            return JsonResponse({"message": "Login successful!", "name": customer.name}, status=200)

        return JsonResponse({"detail": "Invalid email or password."}, status=400)
    return JsonResponse({"detail": "Only POST requests are allowed."}, status=405)




@csrf_exempt
def addtocart(request):
    if request.method == "POST":
        if not request.session.get("user_id"):
            return JsonResponse({"message": "Login required"}, status=401)

        model_type = request.POST.get("model_type")
        item_id = request.POST.get("item_id")

        cart = request.session.get("cart", {})

        if model_type not in cart:
            cart[model_type] = {}
        cart[model_type][item_id] = cart[model_type].get(item_id, 0) + 1

        request.session["cart"] = cart
        return JsonResponse({"message": "Item added to cart", "cart": cart}, status=200)

    return JsonResponse({"message": "Invalid request method"}, status=400)


def confirm_booking(request):
    if request.method == "POST":
        cart_items = request.POST.getlist('cart_items')
        total_amount = request.POST['total_amount']


        user = request.user

        booking = Booking.objects.create(user=user, total_amount=total_amount)
        for item_id in cart_items:
            booking.items.add(item_id)

        return JsonResponse({'message': 'Booking confirmed', 'booking_id': booking.id})

    return JsonResponse({'error': 'Invalid request'}, status=400)




def viewcart(request):
    cart_data = request.session.get("cart", {})
    hotels_ids = Hotels.objects.filter(id__in=cart_data.keys())
    mdata = []
    total_price = 0

    for hid in hotels_ids:
        new_data = {}
        new_data["name"] = hid.name
        new_data["image"] = hid.image.url if hid.image else None
        new_data["price"] = hid.price * cart_data[str(hid.id)]
        total_price += new_data["price"]
        new_data["quantity"] = cart_data[str(hid.id)]
        mdata.append(new_data)

    return JsonResponse({
        "status": "success",
        "hotels": mdata,
        "total_price": total_price
    })


@login_required(login_url='/login/')
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def booknow(request, item_id):
    if not request.user.is_authenticated:
        request.session['book_now_item'] = item_id
        return redirect('login')
    # User authenticated, proceed with booking
    item = get_object_or_404(ItemModel, id=item_id)
    # Booking logic
    return render(request, 'booking_success.html', {'item': item})














