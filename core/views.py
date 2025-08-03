from django.shortcuts import render, redirect, get_object_or_404
from .forms import LostItemForm, FoundItemForm
from .models import LostItem, FoundItem
from django.contrib.auth import login
from .forms import RegisterForm
from django.contrib.auth.decorators import login_required



def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = RegisterForm()
    
    return render(request, 'core/register.html', {'form': form}) 

def home(request):
    query = request.GET.get('q')
    location = request.GET.get('location')

    lost_items = LostItem.objects.all()
    found_items = FoundItem.objects.all()

    if query:
        lost_items = lost_items.filter(title__icontains=query)
        found_items = found_items.filter(title__icontains=query)

    if location:
        lost_items = lost_items.filter(location__icontains=location)
        found_items = found_items.filter(location__icontains=location)

    context = {
        'lost_items': lost_items,
        'found_items': found_items,
    }
    return render(request, 'core/home.html', context)


@login_required
def report_lost(request):
    if request.method == 'POST':
        form = LostItemForm(request.POST, request.FILES)
        if form.is_valid():
            lost_item = form.save(commit=False)
            lost_item.user = request.user
            lost_item.save()
            return redirect('home')
    else:
        form = LostItemForm()
    return render(request, 'core/report_lost.html', {'form': form})

@login_required
def report_found(request):
    if request.method == 'POST':
        form = FoundItemForm(request.POST, request.FILES)
        if form.is_valid():
            found_item = form.save(commit=False)
            found_item.user = request.user
            found_item.save()
            return redirect('home')
    else:
        form = FoundItemForm()
    return render(request, 'core/report_found.html', {'form': form})

@login_required
def profile(request):
    lost_items = request.user.lost_items.all()
    found_items = request.user.found_items.all()
    return render(request, 'core/profile.html', {'lost_items': lost_items, 'found_items': found_items})


@login_required
def mark_returned(request, item_id):
    item = get_object_or_404(LostItem, id=item_id, user=request.user)
    item.is_returned = True
    item.save()
    return redirect('home')

