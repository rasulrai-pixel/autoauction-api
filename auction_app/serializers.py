from rest_framework import serializers
from .models import Car, Auction, Bid, Feedback


class CarSerializer(serializers.ModelSerializer):
    seller_username = serializers.CharField(source='seller.username', read_only=True)

    class Meta:
        model = Car
        fields = '__all__'
        read_only_fields = ['seller']


class AuctionSerializer(serializers.ModelSerializer):
    car_name = serializers.CharField(source='car.__str__', read_only=True)

    class Meta:
        model = Auction
        fields = '__all__'


class BidSerializer(serializers.ModelSerializer):
    buyer_username = serializers.CharField(source='buyer.username', read_only=True)

    class Meta:
        model = Bid
        fields = '__all__'
        read_only_fields = ['buyer', 'created_at']


class FeedbackSerializer(serializers.ModelSerializer):
    buyer_username = serializers.CharField(source='buyer.username', read_only=True)
    seller_username = serializers.CharField(source='seller.username', read_only=True)

    class Meta:
        model = Feedback
        fields = '__all__'
        read_only_fields = ['buyer', 'created_at']