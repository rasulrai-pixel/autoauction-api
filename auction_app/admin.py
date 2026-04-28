from django.contrib import admin
from .models import Car, Auction, Bid, Feedback


admin.site.register(Car)
admin.site.register(Auction)
admin.site.register(Bid)
admin.site.register(Feedback)