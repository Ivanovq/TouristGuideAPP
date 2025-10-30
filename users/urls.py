from django.urls import path
from . import views

from django.urls import path
from . import views

urlpatterns = [
    path('profile/', views.profile_view, name='profile'),
    path('', views.home, name='home'),
    path('locations/<int:location_id>/experiences/', views.experience_list, name='experience_list'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),
    path('user/<int:user_id>/experiences/', views.public_profile, name='public_profile'),
    path('locations/<int:location_id>/add-experience/', views.add_experience, name='add_experience'),

]
