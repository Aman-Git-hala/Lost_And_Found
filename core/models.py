from django.db import models

# standard Django model setup
class Item(models.Model):
    CATEGORY_CHOICES = [
        ('electronics', 'Electronics (Phone, Charger, Earbuds)'),
        ('documents', 'Documents (ID Card, Metro Card, Files)'),
        ('accessories', 'Accessories (Bag, Bottle, Keys)'),
    ]
    
    TYPE_CHOICES = [
        ('lost', 'I Lost this (Kho gaya)'),
        ('found', 'I Found this (Mil gaya)'),
    ]

    title = models.CharField(max_length=200)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    item_type = models.CharField(max_length=10, choices=TYPE_CHOICES, default='found')
    
    description = models.TextField(blank=True, help_text="Details like color, brand, where exactly you found it.")
    location = models.CharField(max_length=100, help_text="e.g., Canteen, CS Lab 1, Near Nescafe, Metro Station Gate")
    image = models.ImageField(upload_to='lost_found_imgs/', blank=True, null=True)
    contact_info = models.CharField(max_length=100, help_text="Phone number or Instagram handle")
    created_at = models.DateTimeField(auto_now_add=True)

    # --- NEW FIELDS FOR RESOLUTION ---
    is_solved = models.BooleanField(default=False)
    solved_by = models.CharField(max_length=200, blank=True, help_text="Who has it now? e.g., 'Submitted to Guard Room' or 'Returned to Owner'")

    def __str__(self):
        return f"{self.title} ({self.get_item_type_display()})"