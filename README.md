# Citadelle Surveillance - Site Web

Site web de la société **Citadelle Surveillance** - Sécurité privée et surveillance.

## Informations de l'entreprise

- **Raison sociale** : CITADELLE SURVEILLANCE
- **SIRET** : 888 579 232 000 24
- **Forme juridique** : SAS (Société par Actions Simplifiée)
- **Capital** : 1 000 €
- **Siège social** : 5 RUE DU ROSSIGNOL, 67100 STRASBOURG
- **Activité** : Sécurité privée (APE 8010Z)
- **Dirigeants** : 
  - Mohammed ELABED (Président)
  - Youssef EL ARBAOUI (Directeur Général)

## Stack technique

- **CMS** : WordPress (version localisée en français)
- **Page Builder** : Elementor Pro avec plusieurs extensions
- **Thème** : Safeguard v2.6.5 (thème premium orienté sécurité)
- **Base de données** : MySQL (citadelle)
- **Serveur** : Linux/Apache

## Structure du site

### Pages principales

1. **Accueil** - Présentation générale des services
2. **Surveillance et Gardiennage** - Services de gardiennage (thème vert-bleu foncé)
3. **Sécurité Incendie** - Services de sécurité incendie (thème rouge)
4. **Sécurité Événementielle** - Services événementiels (thème violet)
5. **Surveillance Mobile** - Services de patrouille (thème vert)
6. **Service d'urgence** - Interventions d'urgence (thème bleu foncé)
7. **Conseils et Formations** - Services de conseil et formation (thème bleu roi)
8. **Nous contacter** - Page de contact

### Plugins principaux

- Elementor & Elementor Pro
- Happy Addons, Premium Addons, Exclusive Addons (extensions Elementor)
- Gravity Forms (gestion des formulaires)
- Revolution Slider
- All in One SEO Pack
- Google Analytics for WordPress

## Installation locale

### Prérequis

- PHP 7.4+
- MySQL 5.7+
- Apache/Nginx
- Composer (optionnel)

### Configuration

1. Importer la base de données depuis `database-backup/database_backup.sql`
2. Copier `wp-config-sample.php` vers `wp-config.php`
3. Configurer les paramètres de base de données dans `wp-config.php`
4. Mettre à jour les URLs du site si nécessaire

### Permissions

```bash
# Permissions recommandées
find . -type d -exec chmod 755 {} \;
find . -type f -exec chmod 644 {} \;
chown -R www-data:www-data .
```

## Développement

### Structure des couleurs par service

- **Gardiennage** : #[vert-bleu foncé]
- **Sécurité Incendie** : #[rouge]
- **Événementiel** : #[violet]
- **Surveillance Mobile** : #[vert]
- **Service d'urgence** : #[bleu foncé]
- **Conseil et Formation** : #[bleu roi]

### Fichiers importants

- `/wp-content/themes/safeguard/` - Thème principal
- `/wp-content/plugins/elementor/` - Page builder
- `/CLAUDE.md` - Documentation pour Claude Code

## Maintenance

### Sauvegardes

Les sauvegardes de la base de données sont stockées dans `/database-backup/`

### Mises à jour

- WordPress Core : Vérifier régulièrement les mises à jour de sécurité
- Plugins : Mettre à jour via l'interface admin
- Thème : Sauvegarder les personnalisations avant mise à jour

## Contact technique

Pour toute question technique concernant ce site, référez-vous au fichier CLAUDE.md pour les instructions détaillées.

---

*Dernière mise à jour : Août 2025*