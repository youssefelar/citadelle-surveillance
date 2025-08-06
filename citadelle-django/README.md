# Citadelle Surveillance - Django Website

Cette application Django remplace le site WordPress Citadelle Surveillance par une solution moderne et sécurisée.

## 🚀 Fonctionnalités

- **Gestion de contenu** : Pages, services, médias avec interface d'administration Django
- **Formulaire de contact** : Système de contact avec protection RGPD
- **Design responsive** : Interface moderne avec Bootstrap 5 et couleurs personnalisées (#0F2C49, #2A2469)
- **SEO optimisé** : Meta tags, Open Graph, Twitter Cards
- **Multilingue** : Support français avec possibilité d'extension
- **Sécurisé** : Protection CSRF, validation des données, headers de sécurité

## 📁 Structure du projet

```
citadelle-django/
├── citadelle/                  # Projet Django principal
│   ├── citadelle/             # Configuration du projet
│   │   ├── settings.py        # Paramètres Django
│   │   ├── urls.py           # URLs principales
│   │   ├── wsgi.py           # Configuration WSGI
│   │   └── asgi.py           # Configuration ASGI
│   ├── website/               # Application principale
│   │   ├── models.py         # Modèles de données
│   │   ├── views.py          # Vues Django
│   │   ├── forms.py          # Formulaires
│   │   ├── admin.py          # Interface d'administration
│   │   ├── urls.py           # URLs de l'app
│   │   ├── context_processors.py  # Processeurs de contexte
│   │   ├── migrations/       # Migrations de base de données
│   │   └── templates/website/  # Templates de l'app
│   ├── templates/            # Templates de base
│   ├── static/               # Fichiers statiques
│   │   ├── css/             # Styles CSS
│   │   ├── js/              # Scripts JavaScript
│   │   └── images/          # Images
│   ├── media/               # Fichiers uploadés
│   └── manage.py            # Script de gestion Django
├── requirements.txt          # Dépendances Python
└── README.md                # Ce fichier
```

## 🛠️ Installation et configuration

### 1. Prérequis

- Python 3.8+
- pip (gestionnaire de paquets Python)
- Virtualenv (recommandé)

### 2. Installation

```bash
# Cloner ou télécharger le projet
cd citadelle-django

# Créer un environnement virtuel
python -m venv venv

# Activer l'environnement virtuel
# Sur Linux/Mac:
source venv/bin/activate
# Sur Windows:
venv\Scripts\activate

# Installer les dépendances
pip install -r requirements.txt
```

### 3. Configuration

```bash
cd citadelle

# Créer la base de données
python manage.py migrate

# Créer un superutilisateur
python manage.py createsuperuser

# Collecter les fichiers statiques (production)
python manage.py collectstatic
```

### 4. Lancement du serveur de développement

```bash
python manage.py runserver
```

Le site sera accessible à l'adresse : http://127.0.0.1:8000/

L'interface d'administration : http://127.0.0.1:8000/admin/

## 📊 Modèles de données

### Page
- Gestion des pages statiques
- Support des templates personnalisés
- Hiérarchie parent-enfant
- Statuts de publication

### Service
- Catalogue des services offerts
- Support des icônes et images
- Services vedettes
- Tarification flexible

### Media
- Gestion centralisée des fichiers
- Support multi-formats
- Métadonnées complètes

### Contact
- Messages de contact
- Suivi du statut (lu/répondu)
- Conformité RGPD

### MenuItem
- Gestion des menus de navigation
- Support hiérarchique
- Emplacements multiples

### SiteSettings
- Configuration globale du site
- Informations de contact
- Réseaux sociaux
- Mode maintenance

## 🎨 Personnalisation

### Couleurs de marque

Les couleurs sont définies dans `static/css/main.css` :

```css
:root {
    --primary-blue: #0F2C49;
    --secondary-blue: #2A2469;
    --accent-blue: #4A90E2;
    /* ... autres couleurs */
}
```

### Templates

- `templates/base.html` : Template de base
- `website/templates/website/` : Templates spécifiques à l'application
- Système d'héritage Django pour la réutilisabilité

### Styles CSS

- Bootstrap 5 pour le framework CSS
- CSS personnalisé dans `static/css/main.css`
- Variables CSS pour une personnalisation facile

## 🔧 Administration

Accédez à l'interface d'administration Django à `/admin/` pour :

- Gérer les pages et services
- Modérer les messages de contact
- Configurer les paramètres du site
- Gérer les menus de navigation
- Uploader et organiser les médias

## 📱 Fonctionnalités techniques

### SEO
- Meta tags automatiques
- Open Graph et Twitter Cards
- URLs SEO-friendly
- Sitemaps XML (à configurer)

### Sécurité
- Protection CSRF
- Headers de sécurité HTTP
- Validation des données
- Protection contre les injections

### Performance
- Fichiers statiques optimisés
- Images responsives
- Code JavaScript moderne
- Gestion du cache (à configurer)

## 🚀 Déploiement en production

### Variables d'environnement recommandées

```bash
export DEBUG=False
export SECRET_KEY='votre-clé-secrète-très-longue'
export ALLOWED_HOSTS='votre-domaine.com,www.votre-domaine.com'
export DATABASE_URL='postgres://user:pass@host:port/dbname'
```

### Configuration serveur web

- Utilisez Gunicorn ou uWSGI comme serveur WSGI
- Configurez Nginx ou Apache comme reverse proxy
- Activez HTTPS avec Let's Encrypt
- Configurez la gestion des fichiers statiques

### Base de données

Pour la production, migrez vers PostgreSQL :

```python
# settings.py
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'citadelle',
        'USER': 'votre_utilisateur',
        'PASSWORD': 'votre_mot_de_passe',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

## 🔄 Migration depuis WordPress

### Données à migrer

1. **Pages WordPress** → Modèle Page
2. **Custom Post Types** → Modèle Service  
3. **Médias** → Modèle Media
4. **Menus** → Modèle MenuItem
5. **Options de thème** → SiteSettings

### Script de migration (à développer)

```python
# management/commands/migrate_wordpress.py
# Script personnalisé pour importer les données WordPress
```

## 📞 Support et maintenance

### Commandes utiles

```bash
# Sauvegarder la base de données
python manage.py dumpdata > backup.json

# Restaurer la base de données
python manage.py loaddata backup.json

# Créer une nouvelle migration
python manage.py makemigrations

# Appliquer les migrations
python manage.py migrate

# Tests
python manage.py test

# Shell Django
python manage.py shell
```

### Logs et debugging

- Activez `DEBUG=True` en développement
- Configurez les logs en production
- Utilisez Django Debug Toolbar pour le profiling

## 📄 Licence

Ce projet est développé pour Citadelle Surveillance. Tous droits réservés.

## 🤝 Contributions

Pour toute question ou amélioration, contactez l'équipe de développement.

---

**Développé avec ❤️ et Django pour Citadelle Surveillance**