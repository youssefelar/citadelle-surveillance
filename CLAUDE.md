# CLAUDE.md

Ce fichier fournit des conseils à Claude Code (claude.ai/code) pour travailler avec le code de ce dépôt.

## Vue d'ensemble du dépôt

Il s'agit d'une installation WordPress (localisée en français) pour un site web de sécurité/surveillance. Le site utilise WordPress avec plusieurs plugins premium et thèmes axés sur la construction de pages avec Elementor.

## Architecture et Structure

### Structure WordPress Core
- **WordPress Core** : Installation WordPress standard avec pack de langue française
- **Thème actif** : Safeguard (v2.6.5) - Thème WordPress axé sur la sécurité
- **Constructeur de pages** : Elementor avec plusieurs plugins d'extensions
- **Base de données** : Base de données MySQL nommée 'citadelle' (identifiants dans wp-config.php)

### Répertoires principaux
- `/wp-admin/` - Zone d'administration WordPress
- `/wp-content/plugins/` - Répertoire des plugins avec 15+ plugins actifs
- `/wp-content/themes/` - Répertoire des thèmes avec safeguard comme thème principal
- `/wp-content/uploads/` - Répertoire de téléchargement des médias
- `/wp-includes/` - Fichiers core WordPress

### Plugins majeurs installés
- **Elementor & Elementor Pro** - Constructeur de pages principal
- **Extensions Elementor multiples** : Happy Addons, Premium Addons, Exclusive Addons, Essential Addons, Element Pack Lite
- **Gravity Forms** - Gestion des formulaires
- **Revolution Slider** - Fonctionnalité slider/carrousel
- **All in One SEO Pack** - Gestion SEO
- **Google Analytics for WordPress** - Intégration analytics
- **WP Mail SMTP** - Configuration email

## Commandes de développement

### Gestion WordPress
```bash
# Accéder à la base de données MySQL
mysql -u root -p'%Yous@dmin2024' citadelle

# Vérifier la version WordPress
grep '\$wp_version' /var/www/html/citadelle-surveillance.fr/wp-includes/version.php

# Voir les logs d'erreur (si le débogage est activé)
tail -f /var/www/html/citadelle-surveillance.fr/wp-content/debug.log

# Définir les bonnes permissions de fichiers (nécessite sudo)
sudo find /var/www/html/citadelle-surveillance.fr -type d -exec chmod 755 {} \;
sudo find /var/www/html/citadelle-surveillance.fr -type f -exec chmod 644 {} \;
sudo chown -R www-data:www-data /var/www/html/citadelle-surveillance.fr
```

### Développement de thème
```bash
# Éditer les fichiers du thème actif
cd /var/www/html/citadelle-surveillance.fr/wp-content/themes/safeguard/

# Vider le cache du thème (si des plugins de cache sont actifs)
rm -rf /var/www/html/citadelle-surveillance.fr/wp-content/cache/*
```

### Développement de plugins
```bash
# Naviguer vers le répertoire des plugins
cd /var/www/html/citadelle-surveillance.fr/wp-content/plugins/

# Vérifier le statut des plugins (nécessite l'installation de WP-CLI)
# wp plugin list --path=/var/www/html/citadelle-surveillance.fr
```

## Fichiers de configuration clés

### wp-config.php
- Configuration de la base de données
- Clés de sécurité et salts
- Paramètres de débogage (actuellement probablement désactivés)
- Configuration du préfixe de table

### .htaccess
- Règles de réécriture d'URL pour les permaliens
- En-têtes de sécurité et restrictions
- Directives de contrôle du cache

## Considérations de développement

### Développement Elementor
- Les widgets personnalisés doivent être ajoutés comme plugins séparés ou dans functions.php du thème
- Utiliser les hooks et filtres Elementor pour la personnalisation
- Les surcharges de template vont dans `/wp-content/themes/safeguard/elementor/`

### Personnalisation du thème
- Thème enfant recommandé pour les modifications afin de préserver les mises à jour
- Le CSS personnalisé peut être ajouté via le Customizer ou les options du thème
- La hiérarchie des templates suit les conventions WordPress standard

### Opérations sur la base de données
- Toujours sauvegarder la base de données avant de modifier le schéma
- Utiliser l'API de base de données WordPress ($wpdb) pour les requêtes personnalisées
- Respecter le préfixe de table wp_ dans les requêtes

### Notes de sécurité
- Les permissions de fichiers doivent être 755 pour les répertoires, 644 pour les fichiers
- wp-config.php doit être protégé de l'accès web
- Les mises à jour régulières du core WordPress, des thèmes et des plugins sont critiques
- Utiliser des requêtes préparées pour toutes les requêtes de base de données

## Tâches courantes

### Créer des types de contenu personnalisés
Ajouter au functions.php du thème ou créer un plugin personnalisé dans `/wp-content/plugins/`

### Ajouter des widgets Elementor personnalisés
Créer une structure de plugin dans `/wp-content/plugins/` avec l'enregistrement approprié du widget Elementor

### Modifier les templates d'email
Utiliser les paramètres du plugin WP Mail SMTP ou se connecter au filtre `wp_mail`

### Gérer les formulaires
Utiliser l'interface d'administration Gravity Forms à `/wp-admin/admin.php?page=gf_edit_forms`

## Tests et débogage

### Activer le mode débogage
Ajouter à wp-config.php :
```php
define( 'WP_DEBUG', true );
define( 'WP_DEBUG_LOG', true );
define( 'WP_DEBUG_DISPLAY', false );
```

### Vérifier les erreurs PHP
```bash
tail -f /var/log/apache2/error.log
# or
tail -f /var/log/nginx/error.log
```

## Optimisation des performances

### Gestion du cache
- Vider le cache du navigateur lors des tests de modifications CSS/JS
- Vider le cache d'objets WordPress si activé
- Vider le cache Elementor depuis la barre d'admin ou les paramètres

### Optimisation de la base de données
- Nettoyage régulier des révisions de posts
- Optimiser périodiquement les tables de base de données
- Surveiller les requêtes lentes dans le log MySQL des requêtes lentes

## Notes importantes

### Problèmes de permissions
- L'installation WordPress appartient à l'utilisateur www-data
- Vous pourriez avoir besoin d'un accès sudo pour modifier directement les fichiers
- Envisagez d'utiliser l'interface d'administration WordPress pour la plupart des changements
- Pour déplacer ce CLAUDE.md vers la racine WordPress : `sudo mv /home/yousadmin/CLAUDE.md /var/www/html/citadelle-surveillance.fr/`

## État actuel du site

### Contenu existant
Le site contient actuellement :
- **11 pages publiées** incluant : Accueil, Services de surveillance, Contact, "En travaux"
- **5 articles de blog**
- **12 portfolios** 
- **6 services**
- **10 produits** (WooCommerce)
- **650 médias** (images/fichiers)
- **25 templates Elementor** publiés

### Répertoires vides (Normal)
Les répertoires suivants sont vides mais c'est **normal** :
- `/wp-content/upgrade/` - Utilisé temporairement lors des mises à jour
- `/wp-content/plugins/elementor-pro/modules/*/assets/` - 39 dossiers vides (Elementor génère les assets dynamiquement)
- Dossiers d'upload mensuels vides (créés automatiquement par WordPress)

### Points d'attention
- Une page "En travaux" existe - certaines sections du site pourraient être en cours de développement
- Présence de "Accueil" et "Accueil1.2" - possible duplication ou test
- Les templates Elementor suggèrent une construction active du site avec le page builder