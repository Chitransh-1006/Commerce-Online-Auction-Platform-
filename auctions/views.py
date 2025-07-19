from django.contrib.auth import authenticate, login, logout
from django.db import IntegrityError
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render,redirect,get_object_or_404
from django.urls import reverse
from .models import User,AuctionListing,Bid,Comment
from decimal import Decimal



def index(request):
    listings = AuctionListing.objects.filter(is_active=True)
    return render(request, "auctions/index.html",{"listings":listings})


def login_view(request):
    if request.method == "POST":

        # Attempt to sign user in
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)

        # Check if authentication successful
        if user is not None:
            login(request, user)
            return HttpResponseRedirect(reverse("index"))
        else:
            return render(request, "auctions/login.html", {
                "message": "Invalid username and/or password."
            })
    else:
        return render(request, "auctions/login.html")


def logout_view(request):
    logout(request)
    return HttpResponseRedirect(reverse("index"))


def register(request):
    if request.method == "POST":
        username = request.POST["username"]
        email = request.POST["email"]

        # Ensure password matches confirmation
        password = request.POST["password"]
        confirmation = request.POST["confirmation"]
        if password != confirmation:
            return render(request, "auctions/register.html", {
                "message": "Passwords must match."
            })

        # Attempt to create new user
        try:
            user = User.objects.create_user(username, email, password)
            user.save()
        except IntegrityError:
            return render(request, "auctions/register.html", {
                "message": "Username already taken."
            })
        login(request, user)
        return HttpResponseRedirect(reverse("index"))
    else:
        return render(request, "auctions/register.html")
    
def create_listing(request):
    if request.user.is_authenticated:
        if request.method == "POST":
            title = request.POST.get("title")
            description = request.POST.get("description")
            starting_bid = Decimal(request.POST.get("starting_bid"))
            image_url = request.POST.get("image_url")
            category = request.POST.get("category")
            listings = AuctionListing(title=title,description=description,starting_bid=starting_bid,image_url=image_url,category=category,owner=request.user)
            listings.save()
            return redirect("index")
        else:
            return render(request, "auctions/create_listing.html")
    return render(request,"auctions/login.html",{"message":"LOGIN FIRST"})

def listing_view(request,listing_id):
    listing = AuctionListing.objects.get(pk=listing_id)
    return render(request, "auctions/listing.html",{"listing":listing})

def add_watchlist(request,listing_id):
    if request.user.is_authenticated:
        listing = get_object_or_404(AuctionListing,pk=listing_id)
        request.user.watchlist.add(listing)
        return redirect("listing", listing_id=listing_id)
def remove_watchlist(request,listing_id):
    if request.user.is_authenticated:
        listing = get_object_or_404(AuctionListing,pk=listing_id)
        request.user.watchlist.remove(listing)
        return redirect("listing" , listing_id = listing_id)
    
def watchlist(request):
    if request.user.is_authenticated:
        listings = request.user.watchlist.all()
        return render(request, "auctions/watchlist.html", {"listings": listings})
def place_bid(request,listing_id):
    if request.user.is_authenticated:
        listing = get_object_or_404(AuctionListing,pk=listing_id)
        if request.method == "POST":
            bid_amount = request.POST.get("bid")
            bid_amount = Decimal(bid_amount)
            highest_bid = listing.bids.order_by("-price").first()
            current_bid = highest_bid.price if highest_bid else listing.starting_bid
            if bid_amount > current_bid :
                bid = Bid(price=bid_amount, listing=listing, person=request.user)
                bid.save()
                return render(request,"auctions/listing.html",{"listing":listing,"message":"Bid placed succesfully"})
            else:
                return render(request,"auctions/listing.html",{"listing":listing,"message":"Your bid must be higher then current bid"})
        else:
            return redirect("listing",listing_id=listing_id)
        
def view_comment(request,listing_id):
    if request.user.is_authenticated:
        listing = get_object_or_404(AuctionListing,pk=listing_id)
        if request.method == "POST":
            comment_text = request.POST.get("comment")
            if not comment_text or comment_text.strip() == "":
                return render(request,"auctions/listing.html",{"listing":listing,"message":"Comment cannot be empty."})
            else:
                comment = Comment(comment=comment_text, person=request.user, listing=listing)
                comment.save()
                return redirect("listing",listing_id=listing_id)
        return redirect("listing",listing_id=listing_id)
def close_auction(request,listing_id):
    if request.user.is_authenticated:
        listing = get_object_or_404(AuctionListing,pk= listing_id)
        if request.user == listing.owner:
            listing.is_active = False
            highest_bid = listing.bids.order_by("-price").first()
            if highest_bid:
                listing.winner = highest_bid.person
            listing.save()
            return render(request,"auctions/listing.html",{"listing":listing,"message":"Congratulation,you won"})
        else:
            return redirect("index")

    return redirect("login")
def categories(request):
    category = AuctionListing.objects.filter(is_active = True)
    active_category = category.values_list('category',flat=True)
    unique_category = list(set(active_category)) 
    return render(request,"auctions/categories.html",{"categories":unique_category})

def category_listing(request,category_name):
    listing = AuctionListing.objects.filter(is_active = True,category= category_name)
    return render(request,"auctions/category_listing.html",{"category":category_name,"listings":listing})


    