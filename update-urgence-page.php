<?php
/**
 * Script pour mettre à jour la page Service d'Urgence
 * À exécuter via WP-CLI ou en ligne de commande
 */

// Charger WordPress
require_once('/var/www/html/citadelle-surveillance.fr/wp-load.php');

// ID de la page Service d'Urgence
$page_id = 20679;

// Nouveau contenu HTML pour la page
$new_content = '
<!-- wp:heading {"level":1,"align":"center"} -->
<h1 class="has-text-align-center">🚨 SERVICE D\'INTERVENTION D\'URGENCE 24H/7J</h1>
<!-- /wp:heading -->

<!-- wp:paragraph {"align":"center","fontSize":"large"} -->
<p class="has-text-align-center has-large-font-size"><strong>Ligne directe d\'urgence : <a href="tel:0680921141">06.80.92.11.41</a></strong></p>
<!-- /wp:paragraph -->

<!-- wp:separator -->
<hr class="wp-block-separator"/>
<!-- /wp:separator -->

<!-- wp:heading -->
<h2>NOTRE ENGAGEMENT : VOTRE SÉCURITÉ IMMÉDIATE</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Citadelle Surveillance dispose d\'une équipe d\'intervention d\'urgence opérationnelle 24 heures sur 24, 7 jours sur 7. Notre service d\'urgence est conçu pour répondre instantanément à toute situation critique nécessitant une intervention sécuritaire immédiate.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2>🎯 NOS SERVICES D\'URGENCE</h2>
<!-- /wp:heading -->

<!-- wp:columns -->
<div class="wp-block-columns">
<!-- wp:column -->
<div class="wp-block-column">
<!-- wp:heading {"level":3} -->
<h3>1. Intervention Rapide sur Site</h3>
<!-- /wp:heading -->
<!-- wp:list -->
<ul>
<li><strong>Temps de réponse garanti : 15-30 minutes</strong> selon la zone</li>
<li>Équipes mobiles prêtes à intervenir</li>
<li>Véhicules d\'intervention équipés et géolocalisés</li>
<li>Coordination avec les forces de l\'ordre si nécessaire</li>
</ul>
<!-- /wp:list -->
</div>
<!-- /wp:column -->

<!-- wp:column -->
<div class="wp-block-column">
<!-- wp:heading {"level":3} -->
<h3>2. Gestion de Crise Sécuritaire</h3>
<!-- /wp:heading -->
<!-- wp:list -->
<ul>
<li>Intrusion ou effraction en cours</li>
<li>Menaces immédiates sur les personnes ou les biens</li>
<li>Évacuation d\'urgence sécurisée</li>
<li>Sécurisation périmétrique immédiate</li>
</ul>
<!-- /wp:list -->
</div>
<!-- /wp:column -->
</div>
<!-- /wp:columns -->

<!-- wp:columns -->
<div class="wp-block-columns">
<!-- wp:column -->
<div class="wp-block-column">
<!-- wp:heading {"level":3} -->
<h3>3. Alarme et Télésurveillance 24/7</h3>
<!-- /wp:heading -->
<!-- wp:list -->
<ul>
<li>Centre de télésurveillance actif en permanence</li>
<li>Levée de doute par vidéo en temps réel</li>
<li>Déclenchement immédiat des procédures d\'intervention</li>
<li>Communication directe avec nos agents sur le terrain</li>
</ul>
<!-- /wp:list -->
</div>
<!-- /wp:column -->

<!-- wp:column -->
<div class="wp-block-column">
<!-- wp:heading {"level":3} -->
<h3>4. Protection d\'Urgence VIP</h3>
<!-- /wp:heading -->
<!-- wp:list -->
<ul>
<li>Mise en place immédiate d\'une protection rapprochée</li>
<li>Escorte sécurisée d\'urgence</li>
<li>Évacuation et mise en sécurité</li>
<li>Protocole discret et confidentiel</li>
</ul>
<!-- /wp:list -->
</div>
<!-- /wp:column -->
</div>
<!-- /wp:columns -->

<!-- wp:separator -->
<hr class="wp-block-separator"/>
<!-- /wp:separator -->

<!-- wp:heading -->
<h2>💼 SITUATIONS D\'INTERVENTION</h2>
<!-- /wp:heading -->

<!-- wp:heading {"level":3} -->
<h3>Nous intervenons immédiatement pour :</h3>
<!-- /wp:heading -->

<!-- wp:columns -->
<div class="wp-block-columns">
<!-- wp:column -->
<div class="wp-block-column">
<!-- wp:heading {"level":4} -->
<h4>✓ Intrusions et effractions</h4>
<!-- /wp:heading -->
<!-- wp:list -->
<ul>
<li>Détection d\'intrusion en temps réel</li>
<li>Intervention physique immédiate</li>
<li>Sécurisation des accès compromis</li>
</ul>
<!-- /wp:list -->
</div>
<!-- /wp:column -->

<!-- wp:column -->
<div class="wp-block-column">
<!-- wp:heading {"level":4} -->
<h4>✓ Alarmes déclenchées</h4>
<!-- /wp:heading -->
<!-- wp:list -->
<ul>
<li>Vérification sur site</li>
<li>Levée de doute professionnelle</li>
<li>Rapport d\'intervention détaillé</li>
</ul>
<!-- /wp:list -->
</div>
<!-- /wp:column -->
</div>
<!-- /wp:columns -->

<!-- wp:columns -->
<div class="wp-block-columns">
<!-- wp:column -->
<div class="wp-block-column">
<!-- wp:heading {"level":4} -->
<h4>✓ Menaces et situations dangereuses</h4>
<!-- /wp:heading -->
<!-- wp:list -->
<ul>
<li>Évaluation rapide de la menace</li>
<li>Mise en sécurité des personnes</li>
<li>Gestion de l\'incident jusqu\'à résolution</li>
</ul>
<!-- /wp:list -->
</div>
<!-- /wp:column -->

<!-- wp:column -->
<div class="wp-block-column">
<!-- wp:heading {"level":4} -->
<h4>✓ Pannes de sécurité critiques</h4>
<!-- /wp:heading -->
<!-- wp:list -->
<ul>
<li>Remplacement d\'urgence d\'agent absent</li>
<li>Défaillance système de sécurité</li>
<li>Renfort immédiat sur site sensible</li>
</ul>
<!-- /wp:list -->
</div>
<!-- /wp:column -->
</div>
<!-- /wp:columns -->

<!-- wp:separator -->
<hr class="wp-block-separator"/>
<!-- /wp:separator -->

<!-- wp:heading -->
<h2>🛡️ NOTRE ÉQUIPE D\'INTERVENTION</h2>
<!-- /wp:heading -->

<!-- wp:columns -->
<div class="wp-block-columns">
<!-- wp:column -->
<div class="wp-block-column">
<!-- wp:heading {"level":3} -->
<h3>Agents Qualifiés et Formés</h3>
<!-- /wp:heading -->
<!-- wp:list -->
<ul>
<li>Agents certifiés CQP APS</li>
<li>Formation continue aux situations d\'urgence</li>
<li>Maîtrise des premiers secours (SST)</li>
<li>Habilitation électrique pour sites industriels</li>
</ul>
<!-- /wp:list -->
</div>
<!-- /wp:column -->

<!-- wp:column -->
<div class="wp-block-column">
<!-- wp:heading {"level":3} -->
<h3>Équipement Professionnel</h3>
<!-- /wp:heading -->
<!-- wp:list -->
<ul>
<li>Véhicules d\'intervention identifiés</li>
<li>Équipements de protection individuelle complets</li>
<li>Moyens de communication cryptés</li>
<li>Matériel de sécurisation d\'urgence</li>
</ul>
<!-- /wp:list -->
</div>
<!-- /wp:column -->
</div>
<!-- /wp:columns -->

<!-- wp:separator -->
<hr class="wp-block-separator"/>
<!-- /wp:separator -->

<!-- wp:heading -->
<h2>📊 PROCESSUS D\'INTERVENTION</h2>
<!-- /wp:heading -->

<!-- wp:table -->
<figure class="wp-block-table"><table><tbody>
<tr><td><strong>1. ALERTE</strong> (0-2 minutes)</td><td>Réception de votre appel d\'urgence<br>Identification immédiate de la situation<br>Localisation précise du site</td></tr>
<tr><td><strong>2. MOBILISATION</strong> (2-5 minutes)</td><td>Déclenchement de l\'équipe la plus proche<br>Briefing rapide de la situation<br>Départ immédiat vers le site</td></tr>
<tr><td><strong>3. INTERVENTION</strong> (15-30 minutes)</td><td>Arrivée sur site<br>Évaluation de la situation<br>Action sécuritaire appropriée</td></tr>
<tr><td><strong>4. RÉSOLUTION</strong></td><td>Sécurisation complète du site<br>Rapport d\'intervention immédiat<br>Suivi post-intervention</td></tr>
</tbody></table></figure>
<!-- /wp:table -->

<!-- wp:separator -->
<hr class="wp-block-separator"/>
<!-- /wp:separator -->

<!-- wp:heading -->
<h2>🏢 SECTEURS D\'INTERVENTION</h2>
<!-- /wp:heading -->

<!-- wp:columns -->
<div class="wp-block-columns">
<!-- wp:column -->
<div class="wp-block-column">
<!-- wp:heading {"level":3} -->
<h3>Sites Industriels et Commerciaux</h3>
<!-- /wp:heading -->
<!-- wp:list -->
<ul>
<li>Usines et entrepôts</li>
<li>Centres commerciaux</li>
<li>Bureaux et sièges sociaux</li>
<li>Chantiers de construction</li>
</ul>
<!-- /wp:list -->
</div>
<!-- /wp:column -->

<!-- wp:column -->
<div class="wp-block-column">
<!-- wp:heading {"level":3} -->
<h3>Établissements Sensibles</h3>
<!-- /wp:heading -->
<!-- wp:list -->
<ul>
<li>Établissements bancaires</li>
<li>Sites pharmaceutiques</li>
<li>Data centers</li>
<li>Infrastructures critiques</li>
</ul>
<!-- /wp:list -->
</div>
<!-- /wp:column -->
</div>
<!-- /wp:columns -->

<!-- wp:separator -->
<hr class="wp-block-separator"/>
<!-- /wp:separator -->

<!-- wp:heading {"align":"center"} -->
<h2 class="has-text-align-center">📞 PROCÉDURE D\'APPEL D\'URGENCE</h2>
<!-- /wp:heading -->

<!-- wp:heading {"level":1,"align":"center"} -->
<h1 class="has-text-align-center">📱 <a href="tel:0680921141">06.80.92.11.41</a></h1>
<!-- /wp:heading -->

<!-- wp:heading {"level":3} -->
<h3>Informations à communiquer :</h3>
<!-- /wp:heading -->

<!-- wp:list {"ordered":true} -->
<ol>
<li><strong>Votre identité</strong> et code client (si applicable)</li>
<li><strong>Localisation précise</strong> de l\'incident</li>
<li><strong>Nature de l\'urgence</strong> (intrusion, menace, alarme...)</li>
<li><strong>Nombre de personnes</strong> présentes sur site</li>
<li><strong>Accès particuliers</strong> ou dangers potentiels</li>
</ol>
<!-- /wp:list -->

<!-- wp:separator -->
<hr class="wp-block-separator"/>
<!-- /wp:separator -->

<!-- wp:heading -->
<h2>✅ POURQUOI CHOISIR CITADELLE SURVEILLANCE ?</h2>
<!-- /wp:heading -->

<!-- wp:columns -->
<div class="wp-block-columns">
<!-- wp:column -->
<div class="wp-block-column">
<!-- wp:heading {"level":3} -->
<h3>Réactivité Garantie</h3>
<!-- /wp:heading -->
<!-- wp:list -->
<ul>
<li>⚡ Intervention en moins de 30 minutes</li>
<li>🕐 Disponibilité 24h/24, 365 jours/an</li>
<li>📍 Couverture régionale étendue</li>
</ul>
<!-- /wp:list -->
</div>
<!-- /wp:column -->

<!-- wp:column -->
<div class="wp-block-column">
<!-- wp:heading {"level":3} -->
<h3>Professionnalisme Certifié</h3>
<!-- /wp:heading -->
<!-- wp:list -->
<ul>
<li>✓ Agrément préfectoral CNAPS</li>
<li>✓ Assurance responsabilité civile professionnelle</li>
<li>✓ Formation continue de nos équipes</li>
</ul>
<!-- /wp:list -->
</div>
<!-- /wp:column -->
</div>
<!-- /wp:columns -->

<!-- wp:separator -->
<hr class="wp-block-separator"/>
<!-- /wp:separator -->

<!-- wp:heading -->
<h2>💰 TARIFICATION D\'URGENCE</h2>
<!-- /wp:heading -->

<!-- wp:heading {"level":3} -->
<h3>Formules d\'abonnement</h3>
<!-- /wp:heading -->

<!-- wp:list -->
<ul>
<li><strong>BASIC</strong> : Intervention sur appel - Facturation à l\'acte</li>
<li><strong>PREMIUM</strong> : 2 interventions incluses/mois + tarif préférentiel</li>
<li><strong>PLATINUM</strong> : Interventions illimitées + service dédié</li>
</ul>
<!-- /wp:list -->

<!-- wp:heading {"level":3} -->
<h3>Intervention ponctuelle</h3>
<!-- /wp:heading -->

<!-- wp:list -->
<ul>
<li>Forfait de base : 150€ HT (première heure)</li>
<li>Heure supplémentaire : 75€ HT</li>
<li>Majoration nuit/weekend : +50%</li>
<li>Devis gratuit pour contrat annuel</li>
</ul>
<!-- /wp:list -->

<!-- wp:paragraph {"fontSize":"small"} -->
<p class="has-small-font-size"><em>TVA 20% applicable - Tarifs indicatifs susceptibles d\'évolution selon la nature de l\'intervention</em></p>
<!-- /wp:paragraph -->

<!-- wp:separator -->
<hr class="wp-block-separator"/>
<!-- /wp:separator -->

<!-- wp:heading {"align":"center"} -->
<h2 class="has-text-align-center">📝 CONTACT ET DEVIS</h2>
<!-- /wp:heading -->

<!-- wp:paragraph {"align":"center"} -->
<p class="has-text-align-center"><strong>Service d\'urgence 24/7</strong><br>
<strong>📞 Urgence : <a href="tel:0680921141">06.80.92.11.41</a></strong></p>
<!-- /wp:paragraph -->

<!-- wp:paragraph {"align":"center"} -->
<p class="has-text-align-center"><strong>Service commercial</strong><br>
Email : urgence@citadelle-surveillance.fr<br>
Devis express : Réponse sous 2 heures</p>
<!-- /wp:paragraph -->

<!-- wp:buttons {"layout":{"type":"flex","justifyContent":"center"}} -->
<div class="wp-block-buttons">
<!-- wp:button {"backgroundColor":"vivid-red"} -->
<div class="wp-block-button"><a class="wp-block-button__link has-vivid-red-background-color has-background" href="/contact">ACTIVER LE SERVICE D\'URGENCE</a></div>
<!-- /wp:button -->
</div>
<!-- /wp:buttons -->

<!-- wp:separator -->
<hr class="wp-block-separator"/>
<!-- /wp:separator -->

<!-- wp:heading -->
<h2>⚠️ RAPPEL IMPORTANT</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>En cas de danger immédiat pour les personnes :</p>
<!-- /wp:paragraph -->

<!-- wp:list {"ordered":true} -->
<ol>
<li><strong>Appelez d\'abord le 17 (Police) ou le 112 (Urgences)</strong></li>
<li><strong>Contactez ensuite notre service d\'urgence</strong></li>
<li><strong>Mettez-vous en sécurité</strong></li>
</ol>
<!-- /wp:list -->

<!-- wp:paragraph -->
<p>Notre service d\'urgence intervient en complément et en coordination avec les forces de l\'ordre pour garantir votre sécurité optimale.</p>
<!-- /wp:paragraph -->

<!-- wp:separator -->
<hr class="wp-block-separator"/>
<!-- /wp:separator -->

<!-- wp:paragraph {"align":"center"} -->
<p class="has-text-align-center"><strong>🔒 CITADELLE SURVEILLANCE</strong><br>
<em>Votre sécurité, Notre priorité absolue</em></p>
<!-- /wp:paragraph -->
';

// Mettre à jour la page
$update_args = array(
    'ID'           => $page_id,
    'post_content' => $new_content,
    'post_status'  => 'publish',
);

$result = wp_update_post($update_args);

if ($result && !is_wp_error($result)) {
    echo "✅ Page Service d\'Urgence mise à jour avec succès!\n";
    echo "URL: https://citadelle-surveillance.fr/index.php/service-durgence/\n";
    
    // Vider le cache si des plugins de cache sont actifs
    if (function_exists('wp_cache_clear_cache')) {
        wp_cache_clear_cache();
        echo "Cache vidé.\n";
    }
    
    // Vider le cache Elementor si présent
    if (class_exists('\Elementor\Plugin')) {
        \Elementor\Plugin::$instance->files_manager->clear_cache();
        echo "Cache Elementor vidé.\n";
    }
} else {
    echo "❌ Erreur lors de la mise à jour de la page.\n";
    if (is_wp_error($result)) {
        echo "Erreur: " . $result->get_error_message() . "\n";
    }
}