from django.contrib import admin
from .models import Neighborhood, Category, House

# Register your models so they appear in the Admin dashboard
admin.site.register(Neighborhood)
admin.site.register(Category)
admin.site.register(House)