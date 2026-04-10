# management/forms.py
from django import forms
from .models import Neighborhood, House, Category

class NeighborhoodForm(forms.ModelForm):
    class Meta:
        model = Neighborhood
        fields = ['name', 'description', 'area_m2']

class HouseForm(forms.ModelForm):
    class Meta:
        model = House
        fields = ['address', 'area', 'category', 'neighborhood']

# management/forms.py
class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name']