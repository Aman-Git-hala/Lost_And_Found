from django import forms
from .models import Item

class ItemForm(forms.ModelForm):
    class Meta:
        model = Item
        fields = ['title', 'category', 'item_type', 'description', 'location', 'image', 'contact_info']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Describe the item...'}),
            'contact_info': forms.TextInput(attrs={'placeholder': 'e.g. 9876543210 or @insta_handle'}),
        }

# --- THIS WAS MISSING ---
class ResolutionForm(forms.ModelForm):
    class Meta:
        model = Item
        fields = ['solved_by']
        labels = {
            'solved_by': 'Where is the item now? / Who claimed it?',
        }
        widgets = {
            'solved_by': forms.TextInput(attrs={'placeholder': 'e.g. Submitted to Office, or Handed to Rahul'}),
        }