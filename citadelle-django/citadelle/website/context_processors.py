from django.conf import settings
from .models import MenuItem, SiteSettings
from .forms import SearchForm


def site_context(request):
    """Add global site context to all templates"""
    
    # Get site settings
    site_settings = SiteSettings.load()
    
    # Get menu items
    main_menu = MenuItem.objects.filter(
        menu_location='main', 
        active=True
    ).select_related('page', 'service')
    
    footer_menu = MenuItem.objects.filter(
        menu_location='footer', 
        active=True
    ).select_related('page', 'service')
    
    # Search form
    search_form = SearchForm()
    
    # Brand colors from settings
    brand_colors = getattr(settings, 'BRAND_COLORS', {})
    
    return {
        'site_settings': site_settings,
        'main_menu': main_menu,
        'footer_menu': footer_menu,
        'search_form': search_form,
        'brand_colors': brand_colors,
        'site_name': getattr(settings, 'SITE_NAME', 'Citadelle Surveillance'),
        'site_description': getattr(settings, 'SITE_DESCRIPTION', ''),
        'contact_email': getattr(settings, 'CONTACT_EMAIL', ''),
    }