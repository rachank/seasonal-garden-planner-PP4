"""
Models for the seasonal garden planning app: choosing different vegetables 
and coordinating each user's own choice of seed planting times.
"""

from django.db import models
from django.contrib.auth.models import User

SEASONAL_OPTIONS = [
    ("winter", "Winter"),
    ("spring", "Spring"),
    ("summer", "Summer"),
    ("autumn", "Autumn"),
]

class Vegetable(models.Model):
    """Information on a vegetable offered, added by the admin."""
    name = models.CharField(max_length=120, unique=True)
    info = models.TextField()
    season = models.CharField(max_length=20, choices=SEASONAL_OPTIONS)
    sowing_time = models.CharField(max_length=120)
    plant_spacing = models.CharField(max_length=120)
    growing_conditions = models.TextField()
    growing_tips = models.TextField(blank=True)

    class Meta:
        """Listing Vegetables alphabetically by name."""
        ordering = ["name"]

        def __str__(self):
            """Show the vegetable's name, ex: in the admin and dropdowns."""
            return self.name


class Reminder(models.Model):
    """A planting date reminder that belongs to one user and is deleted, 
    if their account is deleted."""
    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="reminders"
    )

    #Each reminder links to one vegetable, if admin deletes 
    # the vegetable, its reminders are deleted too.
    vegetable = models.ForeignKey(
        Vegetable, on_delete=models.CASCADE, related_name="reminders"
    )
    planting_date = models.DateField()
    notes = models.TextField(blank=True)
    completed = models.BooleanField(default=False)
    created_on = models.DateTimeField(auto_now_add=True)

    #List reminders in date order
    class Meta:
        ordering = ["planting_date"]

    def __str__(self):
        """Displays the reminder as the vegetable and its planting date."""
        return f"Reminder: Plant {self.vegetable} on {self.planting_date}"



