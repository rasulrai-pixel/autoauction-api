from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CarViewSet, AuctionViewSet, BidViewSet, FeedbackViewSet


router = DefaultRouter()

router.register('cars', CarViewSet)
router.register('auctions', AuctionViewSet)
router.register('bids', BidViewSet)
router.register('feedback', FeedbackViewSet)

urlpatterns = [
    path('', include(router.urls)),
]