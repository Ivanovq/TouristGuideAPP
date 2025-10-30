# Create your views here.
import requests
from django import forms
from django.contrib import messages
from django.contrib.auth.decorators import user_passes_test
from django.shortcuts import render, get_object_or_404, redirect

from .forms import LocationForm, CityForm
from .models import City, Location
import urllib.parse
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
def city_list(request):
    cities = City.objects.all()
    for city in cities:
        if city.latitude and city.longitude:
            url = f"https://api.open-meteo.com/v1/forecast?latitude={city.latitude}&longitude={city.longitude}&current_weather=true"
            try:
                response = requests.get(url)
                data = response.json()
                city.weather = data.get("current_weather", {})
            except:
                city.weather = {}
    return render(request, './../templates/locations/city_list.html', {'cities': cities})

def location_list(request, city_id):
    city = get_object_or_404(City, id=city_id)
    locations = Location.objects.filter(city=city)


    wiki_info = {}
    try:
        wiki_title = urllib.parse.quote(city.name)
        url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{wiki_title}"
        headers = {
            "User-Agent": "DjangoApp/1.0 (contact@example.com)"
        }
        response = requests.get(url, headers=headers, timeout=5)

        if response.status_code == 200 and response.content:
            data = response.json()
            if "extract" in data and data.get("type") != "https://mediawiki.org/wiki/HyperSwitch/errors/not_found":
                wiki_info = {
                    "title": data.get("title"),
                    "description": data.get("description"),
                    "extract": data.get("extract"),
                    "image": data.get("thumbnail", {}).get("source")
                }
        else:
            print(f"Wikipedia returned status {response.status_code} with empty content")
    except Exception as e:
        print(f"Wikipedia error: {e}")



    return render(request, 'locations/location_list.html', {
        'city': city,
        'locations': locations,
        'wiki_info': wiki_info
    })


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'auth/register.html', {'form': form})



@user_passes_test(lambda u: u.is_superuser)
def add_location(request):
    if request.method == 'POST':
        form = LocationForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Location was successfully added.")
            return redirect('city_list')

    else:
        form = LocationForm()
    return render(request, 'locations/add_location.html', {'form': form})

@user_passes_test(lambda u: u.is_superuser)
def add_city(request):
    if request.method == 'POST':
        form = CityForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "City was successfully added.")
            return redirect('city_list')
    else:
        form = CityForm()
    return render(request, 'locations/add_city.html', {'form': form})

