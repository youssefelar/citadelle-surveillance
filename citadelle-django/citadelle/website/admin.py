from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from django.utils.safestring import mark_safe
from .models import Page, Service, Media, Contact, MenuItem, SiteSettings


@admin.register(Page)
class PageAdmin(admin.ModelAdmin):
    """Admin configuration for Page model"""
    list_display = ['title', 'slug', 'status', 'show_in_menu', 'order', 'parent', 'created_at', 'view_on_site_link']
    list_filter = ['status', 'show_in_menu', 'created_at', 'updated_at', 'author']
    search_fields = ['title', 'content', 'meta_description']
    prepopulated_fields = {'slug': ('title',)}
    list_editable = ['status', 'show_in_menu', 'order']
    readonly_fields = ['created_at', 'updated_at']
    raw_id_fields = ['parent', 'author']
    
    fieldsets = (
        ('Contenu principal', {
            'fields': ('title', 'slug', 'content', 'excerpt', 'featured_image')
        }),
        ('Paramètres de publication', {
            'fields': ('status', 'author', 'parent', 'template_name')
        }),
        ('Navigation', {
            'fields': ('show_in_menu', 'order')
        }),
        ('SEO', {
            'fields': ('meta_description', 'meta_keywords'),
            'classes': ('collapse',)
        }),
        ('Métadonnées', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )
    
    def view_on_site_link(self, obj):
        if obj.pk and obj.status == 'published':
            url = obj.get_absolute_url()
            return format_html('<a href="{}" target="_blank">Voir sur le site</a>', url)
        return '-'
    view_on_site_link.short_description = 'Voir sur le site'
    
    def save_model(self, request, obj, form, change):
        if not obj.author:
            obj.author = request.user
        super().save_model(request, obj, form, change)


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    """Admin configuration for Service model"""
    list_display = ['title', 'slug', 'featured', 'active', 'order', 'price_text', 'created_at', 'view_on_site_link']
    list_filter = ['featured', 'active', 'created_at']
    search_fields = ['title', 'description', 'short_description']
    prepopulated_fields = {'slug': ('title',)}
    list_editable = ['featured', 'active', 'order']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Information principale', {
            'fields': ('title', 'slug', 'description', 'short_description')
        }),
        ('Visuel', {
            'fields': ('icon', 'image')
        }),
        ('Paramètres', {
            'fields': ('price_text', 'order', 'featured', 'active')
        }),
        ('SEO', {
            'fields': ('meta_description',),
            'classes': ('collapse',)
        }),
        ('Métadonnées', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )
    
    def view_on_site_link(self, obj):
        if obj.pk and obj.active:
            url = obj.get_absolute_url()
            return format_html('<a href="{}" target="_blank">Voir sur le site</a>', url)
        return '-'
    view_on_site_link.short_description = 'Voir sur le site'


@admin.register(Media)
class MediaAdmin(admin.ModelAdmin):
    """Admin configuration for Media model"""
    list_display = ['title', 'filename_display', 'media_type', 'file_size_display', 'uploaded_at', 'uploaded_by']
    list_filter = ['media_type', 'uploaded_at', 'uploaded_by']
    search_fields = ['title', 'alt_text', 'description', 'file']
    readonly_fields = ['uploaded_at', 'file_size', 'mime_type', 'preview']
    raw_id_fields = ['uploaded_by']
    
    fieldsets = (
        ('Fichier', {
            'fields': ('file', 'preview')
        }),
        ('Informations', {
            'fields': ('title', 'alt_text', 'caption', 'description', 'media_type')
        }),
        ('Métadonnées', {
            'fields': ('file_size', 'mime_type', 'uploaded_at', 'uploaded_by'),
            'classes': ('collapse',)
        })
    )
    
    def filename_display(self, obj):
        return obj.filename
    filename_display.short_description = 'Nom du fichier'
    
    def file_size_display(self, obj):
        if obj.file_size:
            if obj.file_size < 1024:
                return f"{obj.file_size} bytes"
            elif obj.file_size < 1024 * 1024:
                return f"{obj.file_size / 1024:.1f} KB"
            else:
                return f"{obj.file_size / (1024 * 1024):.1f} MB"
        return '-'
    file_size_display.short_description = 'Taille'
    
    def preview(self, obj):
        if obj.file and obj.media_type == 'image':
            return format_html('<img src="{}" style="max-width: 200px; max-height: 200px;" />', obj.file.url)
        return '-'
    preview.short_description = 'Aperçu'
    
    def save_model(self, request, obj, form, change):
        if not obj.uploaded_by:
            obj.uploaded_by = request.user
        super().save_model(request, obj, form, change)


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    """Admin configuration for Contact model"""
    list_display = ['name', 'email', 'subject_display', 'created_at', 'is_read', 'is_replied', 'actions']
    list_filter = ['subject', 'is_read', 'is_replied', 'created_at', 'consent']
    search_fields = ['name', 'email', 'company', 'message']
    readonly_fields = ['created_at', 'ip_address', 'user_agent']
    list_editable = ['is_read', 'is_replied']
    date_hierarchy = 'created_at'
    
    fieldsets = (
        ('Informations de contact', {
            'fields': ('name', 'email', 'phone', 'company')
        }),
        ('Message', {
            'fields': ('subject', 'message')
        }),
        ('Statut', {
            'fields': ('is_read', 'is_replied', 'consent')
        }),
        ('Métadonnées techniques', {
            'fields': ('created_at', 'ip_address', 'user_agent'),
            'classes': ('collapse',)
        })
    )
    
    def subject_display(self, obj):
        return obj.get_subject_display()
    subject_display.short_description = 'Sujet'
    
    def actions(self, obj):
        actions = []
        if not obj.is_read:
            actions.append('<a href="#" onclick="markAsRead({})">Marquer comme lu</a>'.format(obj.pk))
        if not obj.is_replied:
            actions.append('<a href="mailto:{}">Répondre</a>'.format(obj.email))
        return mark_safe(' | '.join(actions)) if actions else '-'
    actions.short_description = 'Actions'
    
    def get_readonly_fields(self, request, obj=None):
        if obj:  # editing an existing object
            return self.readonly_fields + ['name', 'email', 'phone', 'company', 'subject', 'message', 'consent']
        return self.readonly_fields


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    """Admin configuration for MenuItem model"""
    list_display = ['title', 'menu_location', 'parent', 'order', 'active', 'target_blank', 'get_url_display']
    list_filter = ['menu_location', 'active', 'target_blank']
    search_fields = ['title', 'url']
    list_editable = ['order', 'active']
    raw_id_fields = ['parent', 'page', 'service']
    
    fieldsets = (
        ('Informations de base', {
            'fields': ('title', 'menu_location', 'parent', 'icon')
        }),
        ('Destination', {
            'fields': ('page', 'service', 'url'),
            'description': 'Choisissez une page, un service ou saisissez une URL personnalisée'
        }),
        ('Paramètres', {
            'fields': ('order', 'target_blank', 'active')
        })
    )
    
    def get_url_display(self, obj):
        url = obj.get_url()
        if len(url) > 50:
            return url[:47] + '...'
        return url
    get_url_display.short_description = 'URL'
    
    class Media:
        js = ('admin/js/menu_item.js',)


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    """Admin configuration for SiteSettings model"""
    
    fieldsets = (
        ('Informations générales', {
            'fields': ('site_name', 'site_description', 'site_keywords')
        }),
        ('Contact', {
            'fields': ('contact_email', 'contact_phone', 'contact_address')
        }),
        ('Réseaux sociaux', {
            'fields': ('social_facebook', 'social_twitter', 'social_linkedin', 'social_instagram'),
            'classes': ('collapse',)
        }),
        ('Visuels', {
            'fields': ('logo', 'favicon'),
            'classes': ('collapse',)
        }),
        ('Intégrations', {
            'fields': ('google_analytics_id',),
            'classes': ('collapse',)
        }),
        ('Maintenance', {
            'fields': ('maintenance_mode', 'maintenance_message'),
            'classes': ('collapse',)
        }),
        ('Métadonnées', {
            'fields': ('updated_at',),
            'classes': ('collapse',)
        })
    )
    
    readonly_fields = ['updated_at']
    
    def has_add_permission(self, request):
        return False  # Only allow editing, not adding new instances
    
    def has_delete_permission(self, request, obj=None):
        return False  # Don't allow deletion