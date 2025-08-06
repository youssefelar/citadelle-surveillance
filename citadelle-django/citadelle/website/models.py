from django.db import models
from django.urls import reverse
from django.utils import timezone
from django.utils.text import slugify
from django.contrib.auth.models import User


class Page(models.Model):
    """Model for website pages (equivalent to WordPress pages)"""
    STATUS_CHOICES = [
        ('draft', 'Brouillon'),
        ('published', 'Publié'),
        ('private', 'Privé'),
    ]
    
    title = models.CharField('Titre', max_length=200)
    slug = models.SlugField('Slug', max_length=200, unique=True, blank=True)
    content = models.TextField('Contenu', blank=True)
    excerpt = models.TextField('Extrait', max_length=500, blank=True)
    meta_description = models.CharField('Meta description', max_length=160, blank=True)
    meta_keywords = models.CharField('Meta keywords', max_length=200, blank=True)
    featured_image = models.ImageField('Image à la une', upload_to='pages/', blank=True, null=True)
    status = models.CharField('Statut', max_length=20, choices=STATUS_CHOICES, default='draft')
    template_name = models.CharField('Template', max_length=100, blank=True, 
                                   help_text='Nom du template personnalisé (optionnel)')
    order = models.IntegerField('Ordre', default=0)
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, 
                              verbose_name='Page parente', related_name='children')
    show_in_menu = models.BooleanField('Afficher dans le menu', default=True)
    created_at = models.DateTimeField('Créé le', auto_now_add=True)
    updated_at = models.DateTimeField('Modifié le', auto_now=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Auteur', 
                              related_name='pages', null=True, blank=True)
    
    class Meta:
        verbose_name = 'Page'
        verbose_name_plural = 'Pages'
        ordering = ['order', 'title']
    
    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)
    
    def get_absolute_url(self):
        return reverse('website:page_detail', kwargs={'slug': self.slug})


class Service(models.Model):
    """Model for services offered"""
    title = models.CharField('Titre', max_length=200)
    slug = models.SlugField('Slug', max_length=200, unique=True, blank=True)
    description = models.TextField('Description')
    short_description = models.CharField('Description courte', max_length=300, blank=True)
    icon = models.CharField('Icône', max_length=100, blank=True, 
                           help_text='Classe CSS de l\'icône (ex: fas fa-shield-alt)')
    image = models.ImageField('Image', upload_to='services/', blank=True, null=True)
    price_text = models.CharField('Tarif', max_length=100, blank=True, 
                                 help_text='Ex: "À partir de 50€/mois"')
    order = models.IntegerField('Ordre', default=0)
    featured = models.BooleanField('Service vedette', default=False)
    active = models.BooleanField('Actif', default=True)
    meta_description = models.CharField('Meta description', max_length=160, blank=True)
    created_at = models.DateTimeField('Créé le', auto_now_add=True)
    updated_at = models.DateTimeField('Modifié le', auto_now=True)
    
    class Meta:
        verbose_name = 'Service'
        verbose_name_plural = 'Services'
        ordering = ['order', 'title']
    
    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)
    
    def get_absolute_url(self):
        return reverse('website:service_detail', kwargs={'slug': self.slug})


class Media(models.Model):
    """Model for media files management"""
    MEDIA_TYPE_CHOICES = [
        ('image', 'Image'),
        ('video', 'Vidéo'),
        ('document', 'Document'),
        ('other', 'Autre'),
    ]
    
    file = models.FileField('Fichier', upload_to='media/%Y/%m/')
    title = models.CharField('Titre', max_length=200, blank=True)
    alt_text = models.CharField('Texte alternatif', max_length=200, blank=True)
    caption = models.CharField('Légende', max_length=300, blank=True)
    description = models.TextField('Description', blank=True)
    media_type = models.CharField('Type', max_length=20, choices=MEDIA_TYPE_CHOICES, default='image')
    file_size = models.IntegerField('Taille du fichier', null=True, blank=True)
    mime_type = models.CharField('Type MIME', max_length=100, blank=True)
    uploaded_at = models.DateTimeField('Téléchargé le', auto_now_add=True)
    uploaded_by = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Téléchargé par', 
                                   related_name='media_files', null=True, blank=True)
    
    class Meta:
        verbose_name = 'Média'
        verbose_name_plural = 'Médias'
        ordering = ['-uploaded_at']
    
    def __str__(self):
        return self.title or f"Media {self.id}"
    
    @property
    def filename(self):
        return self.file.name.split('/')[-1] if self.file else ''


class Contact(models.Model):
    """Model for contact form submissions"""
    SUBJECT_CHOICES = [
        ('general', 'Demande générale'),
        ('quote', 'Demande de devis'),
        ('support', 'Support technique'),
        ('partnership', 'Partenariat'),
        ('other', 'Autre'),
    ]
    
    name = models.CharField('Nom', max_length=100)
    email = models.EmailField('Email')
    phone = models.CharField('Téléphone', max_length=20, blank=True)
    company = models.CharField('Entreprise', max_length=100, blank=True)
    subject = models.CharField('Sujet', max_length=20, choices=SUBJECT_CHOICES, default='general')
    message = models.TextField('Message')
    consent = models.BooleanField('Consentement RGPD', default=False, 
                                 help_text='Accepte le traitement des données personnelles')
    is_read = models.BooleanField('Lu', default=False)
    is_replied = models.BooleanField('Répondu', default=False)
    created_at = models.DateTimeField('Reçu le', auto_now_add=True)
    ip_address = models.GenericIPAddressField('Adresse IP', null=True, blank=True)
    user_agent = models.TextField('User Agent', blank=True)
    
    class Meta:
        verbose_name = 'Contact'
        verbose_name_plural = 'Contacts'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} - {self.get_subject_display()} ({self.created_at.strftime('%d/%m/%Y')})"
    
    def mark_as_read(self):
        self.is_read = True
        self.save(update_fields=['is_read'])
    
    def mark_as_replied(self):
        self.is_replied = True
        self.save(update_fields=['is_replied'])


class MenuItem(models.Model):
    """Model for navigation menu items"""
    MENU_LOCATION_CHOICES = [
        ('main', 'Menu principal'),
        ('footer', 'Menu footer'),
        ('sidebar', 'Menu latéral'),
    ]
    
    title = models.CharField('Titre', max_length=100)
    url = models.CharField('URL', max_length=200, blank=True, 
                          help_text='URL relative ou absolue')
    page = models.ForeignKey(Page, on_delete=models.CASCADE, null=True, blank=True, 
                            verbose_name='Page liée', 
                            help_text='Sélectionner une page ou saisir une URL personnalisée')
    service = models.ForeignKey(Service, on_delete=models.CASCADE, null=True, blank=True,
                               verbose_name='Service lié')
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, 
                              verbose_name='Élément parent', related_name='children')
    order = models.IntegerField('Ordre', default=0)
    menu_location = models.CharField('Emplacement', max_length=20, choices=MENU_LOCATION_CHOICES, 
                                    default='main')
    icon = models.CharField('Icône', max_length=100, blank=True, 
                           help_text='Classe CSS de l\'icône (optionnel)')
    target_blank = models.BooleanField('Ouvrir dans un nouvel onglet', default=False)
    active = models.BooleanField('Actif', default=True)
    created_at = models.DateTimeField('Créé le', auto_now_add=True)
    
    class Meta:
        verbose_name = 'Élément de menu'
        verbose_name_plural = 'Éléments de menu'
        ordering = ['menu_location', 'order', 'title']
    
    def __str__(self):
        return f"{self.title} ({self.get_menu_location_display()})"
    
    def get_url(self):
        """Return the appropriate URL for this menu item"""
        if self.page:
            return self.page.get_absolute_url()
        elif self.service:
            return self.service.get_absolute_url()
        else:
            return self.url or '#'


class SiteSettings(models.Model):
    """Model for global site settings"""
    site_name = models.CharField('Nom du site', max_length=200, default='Citadelle Surveillance')
    site_description = models.TextField('Description du site', blank=True)
    site_keywords = models.CharField('Mots-clés du site', max_length=500, blank=True)
    contact_email = models.EmailField('Email de contact', blank=True)
    contact_phone = models.CharField('Téléphone de contact', max_length=20, blank=True)
    contact_address = models.TextField('Adresse', blank=True)
    social_facebook = models.URLField('Facebook', blank=True)
    social_twitter = models.URLField('Twitter', blank=True)
    social_linkedin = models.URLField('LinkedIn', blank=True)
    social_instagram = models.URLField('Instagram', blank=True)
    google_analytics_id = models.CharField('Google Analytics ID', max_length=50, blank=True)
    logo = models.ImageField('Logo', upload_to='site/', blank=True, null=True)
    favicon = models.ImageField('Favicon', upload_to='site/', blank=True, null=True)
    maintenance_mode = models.BooleanField('Mode maintenance', default=False)
    maintenance_message = models.TextField('Message de maintenance', blank=True)
    updated_at = models.DateTimeField('Modifié le', auto_now=True)
    
    class Meta:
        verbose_name = 'Paramètres du site'
        verbose_name_plural = 'Paramètres du site'
    
    def __str__(self):
        return self.site_name
    
    def save(self, *args, **kwargs):
        # Ensure only one instance exists
        self.pk = 1
        super().save(*args, **kwargs)
    
    @classmethod
    def load(cls):
        obj, created = cls.objects.get_or_create(pk=1)
        return obj