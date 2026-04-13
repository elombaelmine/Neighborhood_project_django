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
# this is added to filter the dropdown
    def __init__(self, *args, **kwargs):
        # We "pop" the user out of the arguments so the form doesn't get confused
        user = kwargs.pop('user', None)
        super(HouseForm, self).__init__(*args, **kwargs)
        
        # If a user is provided, we filter the neighborhood queryset
        if user:
            self.fields['neighborhood'].queryset = Neighborhood.objects.filter(manager=user)

# management/forms.py
class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name']