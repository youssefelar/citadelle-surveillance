from django.urls import path
from . import views

app_name = 'website'

urlpatterns = [
    # Homepage
    path('', views.HomeView.as_view(), name='home'),
    
    # Pages
    path('page/<slug:slug>/', views.PageDetailView.as_view(), name='page_detail'),
    
    # Services
    path('services/', views.ServiceListView.as_view(), name='service_list'),
    path('services/<slug:slug>/', views.ServiceDetailView.as_view(), name='service_detail'),
    
    # Contact
    path('contact/', views.ContactView.as_view(), name='contact'),
    path('contact/success/', views.ContactSuccessView.as_view(), name='contact_success'),
    
    # About
    path('about/', views.AboutView.as_view(), name='about'),
    
    # Search
    path('search/', views.SearchView.as_view(), name='search'),
]