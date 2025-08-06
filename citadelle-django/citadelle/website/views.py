from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import TemplateView, ListView, DetailView, FormView
from django.contrib import messages
from django.urls import reverse_lazy
from django.db.models import Q
from django.core.paginator import Paginator
from django.http import Http404
from django.utils import timezone
from .models import Page, Service, Contact, MenuItem, SiteSettings
from .forms import ContactForm


class HomeView(TemplateView):
    """Homepage view"""
    template_name = 'website/home.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['featured_services'] = Service.objects.filter(active=True, featured=True)[:3]
        context['all_services'] = Service.objects.filter(active=True)[:6]
        return context


class PageDetailView(DetailView):
    """Detail view for pages"""
    model = Page
    template_name = 'website/page_detail.html'
    context_object_name = 'page'
    slug_field = 'slug'
    
    def get_queryset(self):
        return Page.objects.filter(status='published')
    
    def get_template_names(self):
        templates = []
        if self.object.template_name:
            templates.append(f'website/pages/{self.object.template_name}.html')
        templates.extend([
            f'website/page_{self.object.slug}.html',
            'website/page_detail.html'
        ])
        return templates


class ServiceListView(ListView):
    """List view for services"""
    model = Service
    template_name = 'website/service_list.html'
    context_object_name = 'services'
    paginate_by = 9
    
    def get_queryset(self):
        return Service.objects.filter(active=True)


class ServiceDetailView(DetailView):
    """Detail view for services"""
    model = Service
    template_name = 'website/service_detail.html'
    context_object_name = 'service'
    slug_field = 'slug'
    
    def get_queryset(self):
        return Service.objects.filter(active=True)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Get related services (same category or featured)
        context['related_services'] = Service.objects.filter(
            active=True
        ).exclude(id=self.object.id)[:3]
        return context


class ContactView(FormView):
    """Contact form view"""
    template_name = 'website/contact.html'
    form_class = ContactForm
    success_url = reverse_lazy('website:contact_success')
    
    def form_valid(self, form):
        # Save the contact message
        contact = form.save(commit=False)
        # Add IP address if available
        x_forwarded_for = self.request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            contact.ip_address = x_forwarded_for.split(',')[0]
        else:
            contact.ip_address = self.request.META.get('REMOTE_ADDR')
        
        # Add user agent
        contact.user_agent = self.request.META.get('HTTP_USER_AGENT', '')
        contact.save()
        
        # Show success message
        messages.success(
            self.request, 
            'Votre message a été envoyé avec succès. Nous vous répondrons dans les plus brefs délais.'
        )
        
        return super().form_valid(form)
    
    def form_invalid(self, form):
        messages.error(
            self.request, 
            'Une erreur s\'est produite lors de l\'envoi de votre message. Veuillez vérifier les informations saisies.'
        )
        return super().form_invalid(form)


class ContactSuccessView(TemplateView):
    """Contact success page"""
    template_name = 'website/contact_success.html'


class AboutView(TemplateView):
    """About page view"""
    template_name = 'website/about.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Try to get the about page from the database
        try:
            context['page'] = Page.objects.get(slug='about', status='published')
        except Page.DoesNotExist:
            context['page'] = None
        return context


class SearchView(ListView):
    """Search functionality"""
    template_name = 'website/search.html'
    context_object_name = 'results'
    paginate_by = 10
    
    def get_queryset(self):
        query = self.request.GET.get('q', '').strip()
        if not query:
            return []
        
        # Search in pages and services
        pages = Page.objects.filter(
            Q(title__icontains=query) | 
            Q(content__icontains=query) | 
            Q(excerpt__icontains=query),
            status='published'
        )
        
        services = Service.objects.filter(
            Q(title__icontains=query) | 
            Q(description__icontains=query) | 
            Q(short_description__icontains=query),
            active=True
        )
        
        # Combine results
        results = []
        for page in pages:
            results.append({
                'title': page.title,
                'url': page.get_absolute_url(),
                'excerpt': page.excerpt or page.content[:200] + '...' if page.content else '',
                'type': 'Page'
            })
        
        for service in services:
            results.append({
                'title': service.title,
                'url': service.get_absolute_url(),
                'excerpt': service.short_description or service.description[:200] + '...',
                'type': 'Service'
            })
        
        return results
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['query'] = self.request.GET.get('q', '')
        context['total_results'] = len(self.get_queryset())
        return context