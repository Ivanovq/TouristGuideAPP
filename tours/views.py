from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from .models import Tour, TourRegistration
from django.contrib.auth.decorators import login_required
from .forms import TourForm
from .models import Tour


def tour_detail(request, tour_id):
    tour = get_object_or_404(Tour, id=tour_id)
    tours = Tour.objects.all().order_by('start_date')
    for tour in tours:
        tour.registered_count = tour.tourregistration_set.count()
        tour.free_spots = tour.max_participants - tour.registered_count
    return render(request, 'tours/tour_detail.html', {'tour': tour})

def tour_list(request):
    tours = Tour.objects.all().order_by('start_date')
    return render(request, 'tours/tour_list.html', {'tours': tours})


@login_required
def create_tour(request):
    if request.method == 'POST':
        form = TourForm(request.POST)
        if form.is_valid():
            tour = form.save(commit=False)
            tour.created_by = request.user
            tour.save()
            form.save_m2m()
            return redirect('tour_list')
    else:
        form = TourForm()
    return render(request, 'tours/create_tour.html', {'form': form})


@login_required
def register_for_tour(request, tour_id):
    tour = get_object_or_404(Tour, id=tour_id)
    if TourRegistration.objects.filter(tour=tour, user=request.user).exists():
        messages.warning(request, "You are already registered for this tour.")
    elif tour.tourregistration_set.count() >= tour.max_participants:
        messages.error(request, "This tour is fully booked.")
    else:
        TourRegistration.objects.create(tour=tour, user=request.user)
        messages.success(request, "Tour registration completed successfully.")
    return redirect('tour_detail', tour_id=tour.id)


@login_required
def my_tours(request):
    created_tours = Tour.objects.filter(created_by=request.user)
    joined_tours = Tour.objects.filter(tourregistration__user=request.user).distinct()

    return render(request, 'tours/my_tours.html', {
        'created_tours': created_tours,
        'joined_tours': joined_tours
    })