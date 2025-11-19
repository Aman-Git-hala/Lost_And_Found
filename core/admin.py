from django.contrib import admin
from .models import Item

@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    # This makes the list view show these columns
    list_display = ('title', 'item_type', 'category', 'location', 'created_at')
    
    # This adds filter sidebars for quick sorting
    list_filter = ('item_type', 'category', 'created_at')
    
    # This adds a search box at the top
    search_fields = ('title', 'description', 'location')