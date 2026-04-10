from django.urls import include, path
from . import views

urlpatterns = [
    path('accounts/', include('django.contrib.auth.urls')),
    path('neighborhoods/', views.neighborhood_list, name='neighborhood_list'),
    path('neighborhoods/<int:pk>/', views.neighborhood_detail, name='neighborhood_detail'),
    path('neighborhoods/new/', views.neighborhood_create, name='neighborhood_create'),
    path('houses/new/', views.house_create, name='house_create'),
    path('neighborhoods/<int:pk>/edit/', views.neighborhood_update, name='neighborhood_update'),
    path('neighborhoods/<int:pk>/delete/', views.neighborhood_delete, name='neighborhood_delete'),
    path('houses/<int:pk>/', views.house_detail, name='house_detail'),
    path('categories/', views.category_list, name='category_list'),
    path('categories/new/', views.category_create, name='category_create'),
    path('houses/<int:pk>/edit/', views.house_update, name='house_update'),
    path('houses/<int:pk>/delete/', views.house_delete, name='house_delete'),
    path('categories/<int:pk>/edit/', views.category_update, name='category_update'),
]