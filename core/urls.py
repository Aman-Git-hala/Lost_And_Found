from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('report/', views.report_item, name='report_item'),
    
    # --- NEW URL ---
    path('item/<int:pk>/resolve/', views.mark_resolved, name='mark_resolved'),
]