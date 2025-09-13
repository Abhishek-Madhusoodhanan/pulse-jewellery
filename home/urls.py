from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home, name='home'),

    # Combined login & signup
    path('login/', views.login_view, name='login'),
path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),


    # Shop Gold page
    path("shopGold/", views.shopGold, name="shopGold"),

    # Gold Chain page
    path("goldchain/", views.goldchain, name="goldchain"),

    # Search page
    path("search/", views.search_view, name="search"),

    # Optional alternative URL for gold shop
    path("shop-gold/", views.shopGold, name="shopGold_alt"),

    # Logout
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),

    # category
path('category/', views.category_view, name='category'),

path('noornaments/', views.noornaments_view, name='noornaments'),
path('contact/', views.contact ,name = 'contact'),
path('cart/', views.cart,name = 'cart')
]
