from django.contrib.auth.models import User
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .models import Experience, UserProfile
from .forms import UserProfileForm, ExperienceForm
from locations.models import Location


def experience_list(request, location_id):
    location = get_object_or_404(Location, id=location_id)
    experiences = Experience.objects.filter(location=location).order_by('-created_at')
    return render(request, 'users/experience_list.html', {
        'location': location,
        'experiences': experiences
    })


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '✅ Registration successful! You can now log in.')
            return redirect('login')
        else:
            messages.error(request, '❌ Registration failed. Please check the errors below.')
    else:
        form = UserCreationForm()
    return render(request, 'users/register.html', {'form': form})


@login_required
def profile_view(request):
    profile = UserProfile.objects.get(user=request.user)
    return render(request, 'users/profile.html', {'profile': profile})


def home(request):
    return render(request, 'users/home.html')


@login_required
def edit_profile(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = UserProfileForm(instance=profile)

    return render(request, 'users/edit_profile.html', {'form': form})


def public_profile(request, user_id):
    user = get_object_or_404(User, id=user_id)
    experiences = Experience.objects.filter(user=user).select_related('location').order_by('-created_at')
    return render(request, 'users/public_profile.html', {
        'viewed_user': user,
        'experiences': experiences
    })


@login_required
def add_experience(request, location_id):
    location = get_object_or_404(Location, id=location_id)

    if request.method == 'POST':
        form = ExperienceForm(request.POST)
        if form.is_valid():
            experience = form.save(commit=False)
            experience.user = request.user
            experience.location = location
            experience.save()
            return redirect('experience_list', location_id=location.id)
    else:
        form = ExperienceForm()

    return render(request, 'users/add_experience.html', {
        'form': form,
        'location': location
    })
