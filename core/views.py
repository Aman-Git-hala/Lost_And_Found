from django.shortcuts import render, redirect, get_object_or_404
from .models import Item
from .forms import ItemForm, ResolutionForm

def home(request):
    items = Item.objects.all().order_by('-created_at')
    return render(request, 'core/home.html', {'items': items})

def report_item(request):
    if request.method == 'POST':
        form = ItemForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ItemForm()
    return render(request, 'core/report.html', {'form': form})

# --- NEW VIEW FOR RESOLUTION ---
def mark_resolved(request, pk):
    item = get_object_or_404(Item, pk=pk)
    
    if request.method == 'POST':
        form = ResolutionForm(request.POST, instance=item)
        if form.is_valid():
            item.is_solved = True
            form.save()
            return redirect('home')
    else:
        form = ResolutionForm(instance=item)
        
    return render(request, 'core/resolve.html', {'form': form, 'item': item})