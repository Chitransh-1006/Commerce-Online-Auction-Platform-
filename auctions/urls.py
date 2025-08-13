from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("/login/", views.login_view, name="login"),
    path("/logout/", views.logout_view, name="logout"),
    path("register", views.register, name="register"),
    path("create_listing",views.create_listing,name="create_listing"),
    path("listing/<int:listing_id>", views.listing_view, name="listing"),
    path("watchlist/add/<int:listing_id>", views.add_watchlist, name="add_watchlist"),
    path("watchlist/remove/<int:listing_id>", views.remove_watchlist, name="remove_watchlist"),
    path("watchlist", views.watchlist, name="watchlist"),
    path("listing/<int:listing_id>/bid", views.place_bid, name="place_bid"),
    path("listing/<int:listing_id>/comment", views.view_comment, name="view_comment"),
    path("listing/<int:listing_id>/close", views.close_auction, name="close_auction"),
    path("categories", views.categories, name="categories"),
    path("categories/<str:category_name>", views.category_listing, name="category_listing")
]
