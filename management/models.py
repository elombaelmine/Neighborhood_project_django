from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError

# Requirement: Category corresponds to a type of house [cite: 109]
class Category(models.Model):
    name = models.CharField(max_length=50) # e.g., villa, studio [cite: 109]

    def __str__(self):
        return self.name

# Requirement: Each neighborhood has a name, description, and area [cite: 101]
class Neighborhood(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    area_m2 = models.FloatField()
    manager = models.ForeignKey(User, on_delete=models.CASCADE) # Restricted to logged-in manager [cite: 102]

    def __str__(self):
        return self.name

# Requirement: House has an address, area, category, and neighborhood [cite: 105]
class House(models.Model):
    address = models.CharField(max_length=255)
    area = models.FloatField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    neighborhood = models.ForeignKey(Neighborhood, on_delete=models.CASCADE, related_name='houses')

    # Requirement: Area constraint validation (sum of house areas < neighborhood area) [cite: 106, 126]
    def clean(self):
        current_total_area = sum(h.area for h in self.neighborhood.houses.all())
        
        # If we are updating an existing house, subtract its current area from the calculation
        if self.pk:
            current_total_area -= House.objects.get(pk=self.pk).area
            
        if (current_total_area + self.area) >= self.neighborhood.area_m2:
            raise ValidationError("The total area of houses cannot exceed the neighborhood area.")

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)