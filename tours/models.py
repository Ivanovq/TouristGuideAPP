from django.contrib.auth.models import User
from django.db import models


# Create your models here.
class Tour(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    locations = models.ManyToManyField('locations.Location')
    start_date = models.DateField()
    end_date = models.DateField()
    max_participants = models.IntegerField()
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.name} ({self.start_date} - {self.end_date})"


class TourRegistration(models.Model):
    tour = models.ForeignKey(Tour, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    registered_at = models.DateTimeField(auto_now_add=True)


