from django.urls import path
from . import views

urlpatterns = [
    path('', views.index,name='shopHome'),
    path('about/', views.about,name='aboutUs'),
    path('contact/', views.contact,name='contactUs'),
    path('tracker/', views.tracker,name='TrackingStatus'),
    path('search/', views.search,name='Search'),
    path('products/', views.productView,name='productView'),
    path('checkout/', views.checkout,name='Checkout'),

    
    
]
