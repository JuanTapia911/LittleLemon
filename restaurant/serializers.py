from restaurant.models import MenuItem, Booking
from rest_framework.serializers import ModelSerializer
from django.contrib.auth.models import User


class MenuItemSerializer(ModelSerializer):
    class Meta:
        model = MenuItem
        fields = ['title', 'price', 'inventory']

class BookingSerializer(ModelSerializer):
    class Meta:
        model = Booking
        fields = '__all__'

#define Serializer class for User model
class UserSerializer(ModelSerializer):
    class Meta:
        model = User
        fields = ['url', 'username', 'email', 'groups']
