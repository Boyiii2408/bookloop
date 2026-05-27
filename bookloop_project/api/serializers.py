from rest_framework import serializers
from django.contrib.auth.models import User
from exchange.models import Listing, Request

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password']

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password']
        )
        return user

class RequestSerializer(serializers.ModelSerializer):
    listing_title = serializers.CharField(source='listing.title', read_only=True)
    listing_course = serializers.CharField(source='listing.course_code', read_only=True)
    listing_price = serializers.DecimalField(source='listing.price', max_digits=10, decimal_places=2, read_only=True)
    seller_email = serializers.EmailField(source='listing.owner.email', read_only=True)
    requester_username = serializers.CharField(source='requester.username', read_only=True)

    class Meta:
        model = Request
        fields = ['id', 'listing', 'listing_title', 'listing_course', 'listing_price', 'seller_email', 'requester', 'requester_username', 'message', 'status']
        read_only_fields = ['listing_title', 'listing_course', 'listing_price', 'seller_email', 'requester_username', 'requester']

class ListingSerializer(serializers.ModelSerializer):
    requests = RequestSerializer(many=True, read_only=True)
    owner_username = serializers.CharField(source='owner.username', read_only=True)

    class Meta:
        model = Listing
        fields = ['id', 'title', 'author', 'course_code', 'price', 'condition', 'description', 'owner', 'owner_username', 'is_active', 'requests']
        read_only_fields = ['owner_username', 'owner']
