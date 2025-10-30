from django.contrib import admin

# Register your models here.
from .models import UserProfile, Experience
admin.site.register(UserProfile)
admin.site.register(Experience)
