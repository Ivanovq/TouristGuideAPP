from django.contrib import admin

# Register your models here.
from .models import City, Location

admin.site.register(City)
admin.site.register(Location)