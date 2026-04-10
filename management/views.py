from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Neighborhood, House, Category
from .forms import NeighborhoodForm, HouseForm, CategoryForm

@login_required # Requirement: Login required to access views [cite: 123, 130]
def neighborhood_list(request):
    # Requirement: Only the logged-in manager's data is accessible [cite: 102, 130]
    neighborhoods = Neighborhood.objects.filter(manager=request.user)
    return render(request, 'management/neighborhood_list.html', {'neighborhoods': neighborhoods})

@login_required
def neighborhood_detail(request, pk):
    # Ensure the manager can only view their own neighborhood details [cite: 102, 118]
    neighborhood = get_object_or_404(Neighborhood, pk=pk, manager=request.user)
    return render(request, 'management/neighborhood_detail.html', {'neighborhood': neighborhood})


@login_required
def neighborhood_create(request):
    if request.method == "POST":
        form = NeighborhoodForm(request.POST)
        if form.is_valid():  # Change 'is_view' to 'is_valid' here
            neighborhood = form.save(commit=False)
            neighborhood.manager = request.user 
            neighborhood.save()
            return redirect('neighborhood_list')
    else:
        form = NeighborhoodForm()
    return render(request, 'management/neighborhood_form.html', {'form': form})


# Update Neighborhood
@login_required
def neighborhood_update(request, pk):
    neighborhood = get_object_or_404(Neighborhood, pk=pk, manager=request.user)
    if request.method == "POST":
        form = NeighborhoodForm(request.POST, instance=neighborhood)
        if form.is_valid():
            form.save()
            return redirect('neighborhood_list')
    else:
        form = NeighborhoodForm(instance=neighborhood)
    return render(request, 'management/neighborhood_form.html', {'form': form})

# Delete Neighborhood
@login_required
def neighborhood_delete(request, pk):
    neighborhood = get_object_or_404(Neighborhood, pk=pk, manager=request.user)
    if request.method == "POST":
        neighborhood.delete()
        return redirect('neighborhood_list')
    return render(request, 'management/neighborhood_confirm_delete.html', {'neighborhood': neighborhood})

# management/views.py for house create, details, update, and delete views

@login_required
def house_create(request):
    if request.method == "POST":
        form = HouseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('neighborhood_list')
    else:
        form = HouseForm()
    return render(request, 'management/house_form.html', {'form': form})

@login_required
def house_detail(request, pk):
    # Ensure the manager can only view houses belonging to their neighborhoods
    house = get_object_or_404(House, pk=pk, neighborhood__manager=request.user)
    return render(request, 'management/house_detail.html', {'house': house})

@login_required
def house_update(request, pk):
    house = get_object_or_404(House, pk=pk, neighborhood__manager=request.user)
    if request.method == "POST":
        form = HouseForm(request.POST, instance=house)
        if form.is_valid():
            form.save()
            return redirect('neighborhood_detail', pk=house.neighborhood.pk)
    else:
        form = HouseForm(instance=house)
    return render(request, 'management/house_form.html', {'form': form})

@login_required
def house_delete(request, pk):
    house = get_object_or_404(House, pk=pk, neighborhood__manager=request.user)
    neighborhood_id = house.neighborhood.id
    if request.method == "POST":
        house.delete()
        return redirect('neighborhood_detail', pk=neighborhood_id)
    return render(request, 'management/house_confirm_delete.html', {'house': house})

# management/views.py for category list and create and delete views

@login_required
def category_list(request):
    categories = Category.objects.all()
    return render(request, 'management/category_list.html', {'categories': categories})

@login_required
def category_create(request):
    if request.method == "POST":
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('category_list')
    else:
        form = CategoryForm()
    return render(request, 'management/category_form.html', {'form': form})

@login_required
def category_update(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == "POST":
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            return redirect('category_list')
    else:
        form = CategoryForm(instance=category)
    return render(request, 'management/category_form.html', {'form': form})