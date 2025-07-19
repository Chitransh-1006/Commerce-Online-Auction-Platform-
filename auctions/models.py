from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    watchlist = models.ManyToManyField("AuctionListing", blank=True, related_name="watchlisted_by")

class AuctionListing(models.Model):
    title = models.CharField(max_length=20)
    description = models.TextField()
    starting_bid=models.DecimalField(max_digits=7,decimal_places=2)
    image_url = models.URLField(blank=True,null=True)
    category = models.CharField(max_length=60,blank=True)
    owner = models.ForeignKey(User,on_delete=models.CASCADE,related_name="listings")
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    winner = models.ForeignKey(User,null=True,blank=True,on_delete=models.SET_NULL,related_name="won_auction")
class Bid(models.Model):
    price=models.DecimalField(max_digits=7, decimal_places=2)
    listing =models.ForeignKey(AuctionListing,on_delete=models.CASCADE,related_name="bids")
    person=models.ForeignKey(User, on_delete=models.CASCADE, related_name="bids")
    time = models.DateTimeField(auto_now_add=True)
class Comment(models.Model):
    comment = models.TextField()
    person = models.ForeignKey(User,on_delete=models.CASCADE,related_name="comments")
    listing = models.ForeignKey(AuctionListing,on_delete=models.CASCADE,related_name="comments")
    time = models.DateTimeField(auto_now_add=True)
