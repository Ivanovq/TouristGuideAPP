from django.urls import path
from . import views

from . import views

urlpatterns = [
    path('tours/', views.tour_list, name='tour_list'),
    path('tours/create/', views.create_tour, name='create_tour'),
    path('tours/<int:tour_id>/', views.tour_detail, name='tour_detail'),
    path('tours/<int:tour_id>/register/', views.register_for_tour, name='register_for_tour'),
    path('tours/mine/', views.my_tours, name='my_tours'),

]
