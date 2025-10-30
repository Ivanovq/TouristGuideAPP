from django.urls import path
from . import views

urlpatterns = [
    path('cities/', views.city_list, name='city_list'),
    path('cities/<int:city_id>/locations/', views.location_list, name='location_list'),
    path('locations/add/', views.add_location, name='add_location'),
    path('add-city/', views.add_city, name='add_city'),


]
