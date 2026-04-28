from rest_framework import viewsets
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend

from .models import Car, Auction, Bid, Feedback
from .serializers import CarSerializer, AuctionSerializer, BidSerializer, FeedbackSerializer
from .filters import CarFilter, AuctionFilter
from .permissions import IsAdminRole, IsSellerRole, IsBuyerRole, IsOwnerOrAdmin


class CarViewSet(viewsets.ModelViewSet):
    queryset = Car.objects.all()
    serializer_class = CarSerializer

    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter,
    ]

    filterset_class = CarFilter

    search_fields = [
        'brand',
        'model',
        'description',
    ]

    ordering_fields = [
        'price',
        'year',
        'id',
    ]

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [AllowAny()]

        if self.action == 'create':
            return [IsAuthenticated(), IsSellerRole()]

        if self.action in ['update', 'partial_update', 'destroy']:
            return [IsAuthenticated(), IsOwnerOrAdmin()]

        return [IsAuthenticated()]

    def perform_create(self, serializer):
        serializer.save(seller=self.request.user)


class AuctionViewSet(viewsets.ModelViewSet):
    queryset = Auction.objects.all()
    serializer_class = AuctionSerializer

    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter,
    ]

    filterset_class = AuctionFilter

    search_fields = [
        'car__brand',
        'car__model',
    ]

    ordering_fields = [
        'start_price',
        'min_price',
        'end_time',
        'id',
    ]

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [AllowAny()]

        if self.action == 'create':
            return [IsAuthenticated(), IsSellerRole()]

        if self.action in ['update', 'partial_update', 'destroy']:
            return [IsAuthenticated(), IsOwnerOrAdmin()]

        return [IsAuthenticated()]


class BidViewSet(viewsets.ModelViewSet):
    queryset = Bid.objects.all()
    serializer_class = BidSerializer

    filter_backends = [
        DjangoFilterBackend,
        OrderingFilter,
    ]

    filterset_fields = [
        'auction',
        'buyer',
    ]

    ordering_fields = [
        'amount',
        'created_at',
        'id',
    ]

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [IsAuthenticated()]

        if self.action == 'create':
            return [IsAuthenticated(), IsBuyerRole()]

        if self.action in ['update', 'partial_update', 'destroy']:
            return [IsAuthenticated(), IsOwnerOrAdmin()]

        return [IsAuthenticated()]

    def perform_create(self, serializer):
        serializer.save(buyer=self.request.user)


class FeedbackViewSet(viewsets.ModelViewSet):
    queryset = Feedback.objects.all()
    serializer_class = FeedbackSerializer

    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter,
    ]

    filterset_fields = [
        'seller',
        'buyer',
        'rating',
    ]

    search_fields = [
        'comment',
    ]

    ordering_fields = [
        'rating',
        'created_at',
        'id',
    ]

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [AllowAny()]

        if self.action == 'create':
            return [IsAuthenticated(), IsBuyerRole()]

        if self.action in ['update', 'partial_update', 'destroy']:
            return [IsAuthenticated(), IsOwnerOrAdmin()]

        return [IsAuthenticated()]

    def perform_create(self, serializer):
        serializer.save(buyer=self.request.user)