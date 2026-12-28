# Fiche de livraison : quatre SaaS et nouveau design animé

Décembre 2026, branche `quatre-saas-motion`.

## Ce qui change

- PostPilot et Passe au Vert rejoignent Bâtipro et MyWattUp : carte animée, lien, parcours, tableau des outils, mesures en direct et terminal.
- Le profil est redessiné autour du geste du peintre : le prénom est masqué au ruban, puis révélé par un coup de rouleau.
- Chaque SaaS a sa couleur et sa scène : un devis qui se remplit, un score d'énergie qui monte, une semaine de vidéos qui se publie, un trajet d'examen qui se trace. À côté, un téléphone fait défiler le vrai site.
- Les cartes utilisent la même police de titre et des fonds unis, sans halo, grille ni titre en majuscules.
- La page est plus courte. Le mur de code, les succès, la feuille de route et le terminal sont dans le menu « Voir aussi ».
- La version anglaise, la version textuelle et l'image de partage sont à jour.

## Pour tester

1. Ouvrir le profil et regarder la première image pendant une dizaine de secondes.
2. Cliquer sur les cartes PostPilot et Passe au Vert : chaque site doit s'ouvrir.
3. Déplier « Changer les couleurs du profil » et choisir un thème, puis recharger la page. Le choix s'applique à tous les visiteurs.

## Vérifié

- Tests automatiques du serveur.
- Rendu complet dans Chrome : clair, sombre, largeur mobile, français, anglais, thème « Contraste net » et animations réduites.

## Limites

- La feuille de route montre seulement Bâtipro et MyWattUp : elle publie des titres de modifications, et les dépôts des deux autres SaaS sont privés.
- Les mesures de PostPilot et Passe au Vert commencent à la mise en ligne : leur courbe sur 24 h se remplit au fil des visites.
- Le cache d'images de GitHub se vérifie seulement après la fusion.
- L'image de partage affichée par GitHub se téléverse à la main : Settings, Social preview, fichier `assets/partage.png`.
