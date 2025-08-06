# Generated initial migration for Citadelle Surveillance website

from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='Media',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('file', models.FileField(upload_to='media/%Y/%m/', verbose_name='Fichier')),
                ('title', models.CharField(blank=True, max_length=200, verbose_name='Titre')),
                ('alt_text', models.CharField(blank=True, max_length=200, verbose_name='Texte alternatif')),
                ('caption', models.CharField(blank=True, max_length=300, verbose_name='Légende')),
                ('description', models.TextField(blank=True, verbose_name='Description')),
                ('media_type', models.CharField(choices=[('image', 'Image'), ('video', 'Vidéo'), ('document', 'Document'), ('other', 'Autre')], default='image', max_length=20, verbose_name='Type')),
                ('file_size', models.IntegerField(blank=True, null=True, verbose_name='Taille du fichier')),
                ('mime_type', models.CharField(blank=True, max_length=100, verbose_name='Type MIME')),
                ('uploaded_at', models.DateTimeField(auto_now_add=True, verbose_name='Téléchargé le')),
                ('uploaded_by', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name='media_files', to=settings.AUTH_USER_MODEL, verbose_name='Téléchargé par')),
            ],
            options={
                'verbose_name': 'Média',
                'verbose_name_plural': 'Médias',
                'ordering': ['-uploaded_at'],
            },
        ),
        migrations.CreateModel(
            name='Contact',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=100, verbose_name='Nom')),
                ('email', models.EmailField(max_length=254, verbose_name='Email')),
                ('phone', models.CharField(blank=True, max_length=20, verbose_name='Téléphone')),
                ('company', models.CharField(blank=True, max_length=100, verbose_name='Entreprise')),
                ('subject', models.CharField(choices=[('general', 'Demande générale'), ('quote', 'Demande de devis'), ('support', 'Support technique'), ('partnership', 'Partenariat'), ('other', 'Autre')], default='general', max_length=20, verbose_name='Sujet')),
                ('message', models.TextField(verbose_name='Message')),
                ('consent', models.BooleanField(default=False, help_text='Accepte le traitement des données personnelles', verbose_name='Consentement RGPD')),
                ('is_read', models.BooleanField(default=False, verbose_name='Lu')),
                ('is_replied', models.BooleanField(default=False, verbose_name='Répondu')),
                ('created_at', models.DateTimeField(auto_now_add=True, verbose_name='Reçu le')),
                ('ip_address', models.GenericIPAddressField(blank=True, null=True, verbose_name='Adresse IP')),
                ('user_agent', models.TextField(blank=True, verbose_name='User Agent')),
            ],
            options={
                'verbose_name': 'Contact',
                'verbose_name_plural': 'Contacts',
                'ordering': ['-created_at'],
            },
        ),
        migrations.CreateModel(
            name='Service',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=200, verbose_name='Titre')),
                ('slug', models.SlugField(blank=True, max_length=200, unique=True, verbose_name='Slug')),
                ('description', models.TextField(verbose_name='Description')),
                ('short_description', models.CharField(blank=True, max_length=300, verbose_name='Description courte')),
                ('icon', models.CharField(blank=True, help_text="Classe CSS de l'icône (ex: fas fa-shield-alt)", max_length=100, verbose_name='Icône')),
                ('image', models.ImageField(blank=True, null=True, upload_to='services/', verbose_name='Image')),
                ('price_text', models.CharField(blank=True, help_text='Ex: "À partir de 50€/mois"', max_length=100, verbose_name='Tarif')),
                ('order', models.IntegerField(default=0, verbose_name='Ordre')),
                ('featured', models.BooleanField(default=False, verbose_name='Service vedette')),
                ('active', models.BooleanField(default=True, verbose_name='Actif')),
                ('meta_description', models.CharField(blank=True, max_length=160, verbose_name='Meta description')),
                ('created_at', models.DateTimeField(auto_now_add=True, verbose_name='Créé le')),
                ('updated_at', models.DateTimeField(auto_now=True, verbose_name='Modifié le')),
            ],
            options={
                'verbose_name': 'Service',
                'verbose_name_plural': 'Services',
                'ordering': ['order', 'title'],
            },
        ),
        migrations.CreateModel(
            name='SiteSettings',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('site_name', models.CharField(default='Citadelle Surveillance', max_length=200, verbose_name='Nom du site')),
                ('site_description', models.TextField(blank=True, verbose_name='Description du site')),
                ('site_keywords', models.CharField(blank=True, max_length=500, verbose_name='Mots-clés du site')),
                ('contact_email', models.EmailField(blank=True, max_length=254, verbose_name='Email de contact')),
                ('contact_phone', models.CharField(blank=True, max_length=20, verbose_name='Téléphone de contact')),
                ('contact_address', models.TextField(blank=True, verbose_name='Adresse')),
                ('social_facebook', models.URLField(blank=True, verbose_name='Facebook')),
                ('social_twitter', models.URLField(blank=True, verbose_name='Twitter')),
                ('social_linkedin', models.URLField(blank=True, verbose_name='LinkedIn')),
                ('social_instagram', models.URLField(blank=True, verbose_name='Instagram')),
                ('google_analytics_id', models.CharField(blank=True, max_length=50, verbose_name='Google Analytics ID')),
                ('logo', models.ImageField(blank=True, null=True, upload_to='site/', verbose_name='Logo')),
                ('favicon', models.ImageField(blank=True, null=True, upload_to='site/', verbose_name='Favicon')),
                ('maintenance_mode', models.BooleanField(default=False, verbose_name='Mode maintenance')),
                ('maintenance_message', models.TextField(blank=True, verbose_name='Message de maintenance')),
                ('updated_at', models.DateTimeField(auto_now=True, verbose_name='Modifié le')),
            ],
            options={
                'verbose_name': 'Paramètres du site',
                'verbose_name_plural': 'Paramètres du site',
            },
        ),
        migrations.CreateModel(
            name='Page',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=200, verbose_name='Titre')),
                ('slug', models.SlugField(blank=True, max_length=200, unique=True, verbose_name='Slug')),
                ('content', models.TextField(blank=True, verbose_name='Contenu')),
                ('excerpt', models.TextField(blank=True, max_length=500, verbose_name='Extrait')),
                ('meta_description', models.CharField(blank=True, max_length=160, verbose_name='Meta description')),
                ('meta_keywords', models.CharField(blank=True, max_length=200, verbose_name='Meta keywords')),
                ('featured_image', models.ImageField(blank=True, null=True, upload_to='pages/', verbose_name='Image à la une')),
                ('status', models.CharField(choices=[('draft', 'Brouillon'), ('published', 'Publié'), ('private', 'Privé')], default='draft', max_length=20, verbose_name='Statut')),
                ('template_name', models.CharField(blank=True, help_text='Nom du template personnalisé (optionnel)', max_length=100, verbose_name='Template')),
                ('order', models.IntegerField(default=0, verbose_name='Ordre')),
                ('show_in_menu', models.BooleanField(default=True, verbose_name='Afficher dans le menu')),
                ('created_at', models.DateTimeField(auto_now_add=True, verbose_name='Créé le')),
                ('updated_at', models.DateTimeField(auto_now=True, verbose_name='Modifié le')),
                ('author', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name='pages', to=settings.AUTH_USER_MODEL, verbose_name='Auteur')),
                ('parent', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name='children', to='website.page', verbose_name='Page parente')),
            ],
            options={
                'verbose_name': 'Page',
                'verbose_name_plural': 'Pages',
                'ordering': ['order', 'title'],
            },
        ),
        migrations.CreateModel(
            name='MenuItem',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=100, verbose_name='Titre')),
                ('url', models.CharField(blank=True, help_text='URL relative ou absolue', max_length=200, verbose_name='URL')),
                ('order', models.IntegerField(default=0, verbose_name='Ordre')),
                ('menu_location', models.CharField(choices=[('main', 'Menu principal'), ('footer', 'Menu footer'), ('sidebar', 'Menu latéral')], default='main', max_length=20, verbose_name='Emplacement')),
                ('icon', models.CharField(blank=True, help_text="Classe CSS de l'icône (optionnel)", max_length=100, verbose_name='Icône')),
                ('target_blank', models.BooleanField(default=False, verbose_name='Ouvrir dans un nouvel onglet')),
                ('active', models.BooleanField(default=True, verbose_name='Actif')),
                ('created_at', models.DateTimeField(auto_now_add=True, verbose_name='Créé le')),
                ('page', models.ForeignKey(blank=True, help_text='Sélectionner une page ou saisir une URL personnalisée', null=True, on_delete=django.db.models.deletion.CASCADE, to='website.page', verbose_name='Page liée')),
                ('parent', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name='children', to='website.menuitem', verbose_name='Élément parent')),
                ('service', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, to='website.service', verbose_name='Service lié')),
            ],
            options={
                'verbose_name': 'Élément de menu',
                'verbose_name_plural': 'Éléments de menu',
                'ordering': ['menu_location', 'order', 'title'],
            },
        ),
    ]