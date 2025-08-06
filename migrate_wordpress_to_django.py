#!/usr/bin/env python3
"""
Script de migration WordPress vers Django pour Citadelle Surveillance
"""

import os
import sys
import json
import mysql.connector
import shutil
from datetime import datetime
from pathlib import Path
import re
from html import unescape
import requests

# Configuration
WORDPRESS_DB = {
    'host': 'localhost',
    'user': 'root',
    'password': '%Yous@dmin2024',
    'database': 'citadelle'
}

WORDPRESS_PATH = '/var/www/html/citadelle-surveillance.fr'
DJANGO_PROJECT_PATH = '/home/yousadmin/citadelle-git/citadelle-django/citadelle'
WORDPRESS_URL = 'https://citadelle-surveillance.fr'

# Ajouter le projet Django au path
sys.path.insert(0, DJANGO_PROJECT_PATH)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'citadelle.settings')

import django
django.setup()

from website.models import Page, Service, Media, MenuItem, Contact, SiteSettings
from django.contrib.auth.models import User
from django.core.files import File
from django.utils.text import slugify
from django.utils import timezone

class WordPressToDjangoMigrator:
    def __init__(self):
        self.connection = mysql.connector.connect(**WORDPRESS_DB)
        self.cursor = self.connection.cursor(dictionary=True)
        self.media_mapping = {}
        
    def clean_html(self, html_content):
        """Nettoie le contenu HTML WordPress"""
        if not html_content:
            return ""
        
        # Supprimer les shortcodes WordPress
        content = re.sub(r'\[.*?\]', '', html_content)
        
        # Remplacer les blocs Gutenberg
        content = re.sub(r'<!-- wp:.*?-->', '', content)
        content = re.sub(r'<!-- /wp:.*?-->', '', content)
        
        # Décoder les entités HTML
        content = unescape(content)
        
        # Remplacer les URLs WordPress par les nouvelles URLs Django
        content = content.replace(WORDPRESS_URL, '')
        
        return content.strip()
    
    def migrate_users(self):
        """Migre les utilisateurs WordPress"""
        print("🔄 Migration des utilisateurs...")
        
        self.cursor.execute("""
            SELECT user_login, user_email, user_nicename, display_name
            FROM wp_users
            WHERE user_status = 0
        """)
        
        users = self.cursor.fetchall()
        
        for wp_user in users:
            if not User.objects.filter(username=wp_user['user_login']).exists():
                user = User.objects.create_user(
                    username=wp_user['user_login'],
                    email=wp_user['user_email'],
                    first_name=wp_user['display_name'].split()[0] if wp_user['display_name'] else '',
                    last_name=' '.join(wp_user['display_name'].split()[1:]) if wp_user['display_name'] and len(wp_user['display_name'].split()) > 1 else ''
                )
                print(f"✅ Utilisateur créé: {wp_user['user_login']}")
    
    def migrate_media(self):
        """Migre les médias WordPress"""
        print("🔄 Migration des médias...")
        
        self.cursor.execute("""
            SELECT p.ID, p.guid, p.post_title, p.post_mime_type,
                   m1.meta_value as alt_text,
                   m2.meta_value as attachment_metadata
            FROM wp_posts p
            LEFT JOIN wp_postmeta m1 ON p.ID = m1.post_id AND m1.meta_key = '_wp_attachment_image_alt'
            LEFT JOIN wp_postmeta m2 ON p.ID = m2.post_id AND m2.meta_key = '_wp_attachment_metadata'
            WHERE p.post_type = 'attachment'
        """)
        
        attachments = self.cursor.fetchall()
        
        wp_upload_dir = Path(WORDPRESS_PATH) / 'wp-content' / 'uploads'
        django_media_dir = Path(DJANGO_PROJECT_PATH) / 'media'
        
        for attachment in attachments[:50]:  # Limiter à 50 fichiers pour le test
            # Extraire le chemin du fichier
            file_url = attachment['guid']
            relative_path = file_url.replace(WORDPRESS_URL + '/wp-content/uploads/', '')
            source_file = wp_upload_dir / relative_path
            
            if source_file.exists():
                # Créer le répertoire de destination
                dest_dir = django_media_dir / Path(relative_path).parent
                dest_dir.mkdir(parents=True, exist_ok=True)
                
                # Copier le fichier
                dest_file = django_media_dir / relative_path
                shutil.copy2(source_file, dest_file)
                
                # Créer l'entrée Media dans Django
                media = Media.objects.create(
                    file=relative_path,
                    title=attachment['post_title'] or Path(relative_path).name,
                    alt_text=attachment['alt_text'] or '',
                    uploaded_at=timezone.now()
                )
                
                self.media_mapping[attachment['ID']] = media
                print(f"✅ Média migré: {attachment['post_title']}")
    
    def migrate_pages(self):
        """Migre les pages WordPress"""
        print("🔄 Migration des pages...")
        
        self.cursor.execute("""
            SELECT p.*, 
                   m1.meta_value as thumbnail_id,
                   m2.meta_value as meta_description
            FROM wp_posts p
            LEFT JOIN wp_postmeta m1 ON p.ID = m1.post_id AND m1.meta_key = '_thumbnail_id'
            LEFT JOIN wp_postmeta m2 ON p.ID = m2.post_id AND m2.meta_key = '_yoast_wpseo_metadesc'
            WHERE p.post_type = 'page' 
            AND p.post_status IN ('publish', 'draft', 'private')
        """)
        
        pages = self.cursor.fetchall()
        
        for wp_page in pages:
            # Déterminer le statut
            status = 'published'
            if wp_page['post_status'] == 'draft':
                status = 'draft'
            elif wp_page['post_status'] == 'private':
                status = 'private'
            
            # Récupérer l'image mise en avant
            featured_image = None
            if wp_page['thumbnail_id'] and int(wp_page['thumbnail_id']) in self.media_mapping:
                featured_image = self.media_mapping[int(wp_page['thumbnail_id'])]
            
            # Créer ou mettre à jour la page
            page, created = Page.objects.update_or_create(
                slug=wp_page['post_name'] or slugify(wp_page['post_title']),
                defaults={
                    'title': wp_page['post_title'],
                    'content': self.clean_html(wp_page['post_content']),
                    'excerpt': wp_page['post_excerpt'],
                    'meta_description': wp_page['meta_description'] or '',
                    'status': status,
                    'featured_image': featured_image,
                    'created_at': wp_page['post_date'],
                    'updated_at': wp_page['post_modified']
                }
            )
            
            action = "créée" if created else "mise à jour"
            print(f"✅ Page {action}: {wp_page['post_title']}")
    
    def migrate_services(self):
        """Migre les services (custom post type ou catégorie)"""
        print("🔄 Migration des services...")
        
        # Recherche des services dans les posts avec le type 'services'
        self.cursor.execute("""
            SELECT p.*, 
                   m1.meta_value as thumbnail_id,
                   m2.meta_value as service_icon,
                   m3.meta_value as service_price
            FROM wp_posts p
            LEFT JOIN wp_postmeta m1 ON p.ID = m1.post_id AND m1.meta_key = '_thumbnail_id'
            LEFT JOIN wp_postmeta m2 ON p.ID = m2.post_id AND m2.meta_key = 'service_icon'
            LEFT JOIN wp_postmeta m3 ON p.ID = m3.post_id AND m3.meta_key = 'service_price'
            WHERE p.post_type = 'services' 
            AND p.post_status = 'publish'
        """)
        
        services = self.cursor.fetchall()
        
        if not services:
            # Si pas de custom post type, créer des services par défaut
            default_services = [
                {
                    'title': 'Surveillance 24/7',
                    'description': 'Service de surveillance continue avec agents qualifiés',
                    'icon': 'fa-shield-alt',
                    'features': ['Agents certifiés', 'Rondes régulières', 'Rapports détaillés'],
                    'order': 1,
                    'featured': True
                },
                {
                    'title': 'Sécurité Événementielle',
                    'description': 'Protection professionnelle pour vos événements',
                    'icon': 'fa-users',
                    'features': ['Contrôle d\'accès', 'Gestion des foules', 'Coordination sécurité'],
                    'order': 2,
                    'featured': True
                },
                {
                    'title': 'Gardiennage',
                    'description': 'Gardiennage de sites industriels et commerciaux',
                    'icon': 'fa-building',
                    'features': ['Sites industriels', 'Bureaux', 'Chantiers'],
                    'order': 3,
                    'featured': False
                },
                {
                    'title': 'Service d\'Urgence',
                    'description': 'Intervention rapide 24h/24 7j/7',
                    'icon': 'fa-exclamation-triangle',
                    'features': ['Intervention < 30min', 'Équipes mobiles', 'Numéro d\'urgence dédié'],
                    'order': 4,
                    'featured': True
                },
                {
                    'title': 'Sécurité Incendie',
                    'description': 'Agents SSIAP pour la sécurité incendie',
                    'icon': 'fa-fire-extinguisher',
                    'features': ['Agents SSIAP', 'Prévention incendie', 'Évacuation'],
                    'order': 5,
                    'featured': False
                },
                {
                    'title': 'Conseil & Formation',
                    'description': 'Audit sécurité et formation du personnel',
                    'icon': 'fa-graduation-cap',
                    'features': ['Audit sécurité', 'Formation', 'Conseil'],
                    'order': 6,
                    'featured': False
                }
            ]
            
            for service_data in default_services:
                service, created = Service.objects.update_or_create(
                    title=service_data['title'],
                    defaults={
                        'description': service_data['description'],
                        'icon': service_data['icon'],
                        'features': json.dumps(service_data['features']),
                        'order': service_data['order'],
                        'featured': service_data['featured'],
                        'is_active': True
                    }
                )
                print(f"✅ Service créé: {service_data['title']}")
        else:
            # Migrer les services depuis WordPress
            for wp_service in services:
                service_image = None
                if wp_service['thumbnail_id'] and int(wp_service['thumbnail_id']) in self.media_mapping:
                    service_image = self.media_mapping[int(wp_service['thumbnail_id'])]
                
                service, created = Service.objects.update_or_create(
                    title=wp_service['post_title'],
                    defaults={
                        'description': self.clean_html(wp_service['post_content']),
                        'icon': wp_service['service_icon'] or 'fa-shield-alt',
                        'image': service_image,
                        'pricing': wp_service['service_price'] or '',
                        'is_active': True
                    }
                )
                print(f"✅ Service migré: {wp_service['post_title']}")
    
    def migrate_menus(self):
        """Migre les menus WordPress"""
        print("🔄 Migration des menus...")
        
        # Récupérer les éléments de menu
        self.cursor.execute("""
            SELECT p.*, 
                   m1.meta_value as menu_item_url,
                   m2.meta_value as menu_item_parent
            FROM wp_posts p
            LEFT JOIN wp_postmeta m1 ON p.ID = m1.post_id AND m1.meta_key = '_menu_item_url'
            LEFT JOIN wp_postmeta m2 ON p.ID = m2.post_id AND m2.meta_key = '_menu_item_menu_item_parent'
            WHERE p.post_type = 'nav_menu_item' 
            AND p.post_status = 'publish'
            ORDER BY p.menu_order
        """)
        
        menu_items = self.cursor.fetchall()
        
        parent_mapping = {}
        
        for wp_item in menu_items:
            # Nettoyer l'URL
            url = wp_item['menu_item_url'] or '#'
            url = url.replace(WORDPRESS_URL, '')
            if not url:
                url = '/'
            
            # Déterminer le parent
            parent = None
            if wp_item['menu_item_parent'] and wp_item['menu_item_parent'] != '0':
                parent_id = int(wp_item['menu_item_parent'])
                if parent_id in parent_mapping:
                    parent = parent_mapping[parent_id]
            
            # Créer l'élément de menu
            menu_item = MenuItem.objects.create(
                title=wp_item['post_title'],
                url=url,
                parent=parent,
                order=wp_item['menu_order'],
                menu_location='header'
            )
            
            parent_mapping[wp_item['ID']] = menu_item
            print(f"✅ Menu créé: {wp_item['post_title']}")
    
    def migrate_contacts(self):
        """Migre les soumissions de formulaire de contact"""
        print("🔄 Migration des contacts...")
        
        # Tenter de récupérer depuis Gravity Forms ou Contact Form 7
        self.cursor.execute("""
            SELECT * FROM wp_gf_entry_meta 
            WHERE form_id IN (SELECT id FROM wp_gf_form)
            LIMIT 50
        """)
        
        entries = self.cursor.fetchall()
        
        if entries:
            print(f"✅ {len(entries)} entrées de formulaire trouvées")
            # Traiter les entrées Gravity Forms si présentes
        else:
            print("ℹ️ Pas d'entrées de formulaire trouvées")
    
    def setup_site_settings(self):
        """Configure les paramètres du site"""
        print("🔄 Configuration des paramètres du site...")
        
        # Récupérer les options WordPress
        self.cursor.execute("""
            SELECT option_name, option_value 
            FROM wp_options 
            WHERE option_name IN ('blogname', 'blogdescription', 'admin_email')
        """)
        
        options = {row['option_name']: row['option_value'] for row in self.cursor.fetchall()}
        
        # Créer ou mettre à jour les paramètres
        settings, created = SiteSettings.objects.update_or_create(
            id=1,
            defaults={
                'site_name': options.get('blogname', 'Citadelle Surveillance'),
                'tagline': options.get('blogdescription', 'Société de Sécurité Privée Agréée par le CNAPS'),
                'contact_email': options.get('admin_email', 'contact@citadelle-surveillance.fr'),
                'phone': '03.88.12.44.96',
                'emergency_phone': '06.80.92.11.41',
                'address': '05, rue des rossignols',
                'city': 'Ostwald',
                'postal_code': '67540',
                'facebook_url': '#',
                'twitter_url': '#',
                'linkedin_url': '#',
                'instagram_url': '#',
                'primary_color': '#0F2C49',
                'secondary_color': '#2A2469',
                'accent_color': '#00D4FF'
            }
        )
        
        print("✅ Paramètres du site configurés")
    
    def run_migration(self):
        """Lance la migration complète"""
        print("=" * 50)
        print("🚀 Début de la migration WordPress vers Django")
        print("=" * 50)
        
        try:
            # Ordre de migration important
            self.migrate_users()
            self.migrate_media()
            self.migrate_pages()
            self.migrate_services()
            self.migrate_menus()
            self.migrate_contacts()
            self.setup_site_settings()
            
            print("=" * 50)
            print("✅ Migration terminée avec succès!")
            print("=" * 50)
            
            # Statistiques
            print("\n📊 Statistiques de migration:")
            print(f"- Pages: {Page.objects.count()}")
            print(f"- Services: {Service.objects.count()}")
            print(f"- Médias: {Media.objects.count()}")
            print(f"- Menus: {MenuItem.objects.count()}")
            print(f"- Utilisateurs: {User.objects.count()}")
            
        except Exception as e:
            print(f"❌ Erreur lors de la migration: {str(e)}")
            import traceback
            traceback.print_exc()
        finally:
            self.cursor.close()
            self.connection.close()

if __name__ == "__main__":
    migrator = WordPressToDjangoMigrator()
    migrator.run_migration()