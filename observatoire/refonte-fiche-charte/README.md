# Refonte du haut de page des fiches charte

Cahier des charges pour la page de détail d'une charte (`/charte/:slug`) du site [education.lecercle.ai](https://education.lecercle.ai/). Il porte sur la zone visible sans défiler : du fil d'Ariane jusqu'à la fin de la carte d'en-tête. Le reste de la page ne change pas.

Fichiers :

- `maquette.html` : diagnostic, maquettes desktop, mobile et cadre officiel, règles d'affichage. À ouvrir dans un navigateur.
- `avant.jpg` : page actuelle à 1440 × 900, relevée le 29 novembre 2026.
- `maquette-desktop.png`, `maquette-cadre-officiel.png` : captures des maquettes.

## Objectif

La synthèse et les trois règles clés de la charte doivent être visibles sans défiler sur un écran de 1440 × 900. Aujourd'hui, le bloc « En bref » commence à 913 px, sous la ligne de flottaison.

## Constats

1. Le résumé et les règles concrètes sont sous la ligne de flottaison (sur mobile, plus d'un écran plus bas).
2. Huit badges issus de cinq classifications, sans hiérarchie. Les codes P / D / V ne s'expliquent qu'au survol, inutilisable au toucher. La couleur ne suit aucune règle.
3. « V1 » désigne à la fois la version du document (dans le titre) et le niveau 1 de l'échelle de vérification (dans un badge).
4. L'encadré jaune « Version archivée » ressemble à une alerte, et son lien « PDF archivé » fait souvent doublon avec « Télécharger le document ».
5. Fil d'Ariane et « Retour à l'exploration » empilés, cinq boutons de même poids, trois formats de date.

## Changements

### Navigation

- Supprimer « Retour à l'exploration ». Garder le fil d'Ariane, premier niveau précédé d'une flèche (« ← Explorer », ou « ← Cadres officiels » pour un document de référence officiel), puis l'établissement. Ne plus y répéter le titre.

### Carte d'en-tête, colonne de gauche

Deux colonnes sur desktop (colonne de droite d'environ 300 px), une seule sous 900 px. À gauche, dans cet ordre :

- **Ligne d'identité** : type de document en étiquette grise mono, en casse phrase (« Charte d'établissement »), logo de l'établissement en 28 px, nom de l'établissement en lien vers sa fiche.
- **Titre** : `clamp(1.75rem, 3.2vw, 2.5rem)`, Playfair, `text-wrap: balance`. Retirer un suffixe de version du type « (V1) » et l'afficher en « Version 1 » dans les métadonnées.
- **Métadonnées** : version, date de publication, date d'ajout, badge de fraîcheur s'il existe, séparés par un point médian. Un seul format de date, long, en français (`Intl.DateTimeFormat('fr-FR', { dateStyle: 'long' })`, mois et année seuls si la date est partielle).
- **Repères** (documents de référence officiels seulement) : « Portée · Niveau · Périmètre ».
- **Synthèse** : une ou deux premières phrases du résumé. Si le résumé est vide : « Résumé en attente. » en gris italique.
- **Trois cartes** (voir plus bas).
- **Profil** : puces grises neutres (profil d'usage, niveau d'encadrement, type, nature du dispositif) et lien « Voir l'analyse » vers la section Profil d'usage. Supprimer l'ancienne rangée de badges colorés.

### Les trois cartes

Règle d'affichage :

1. Valeurs P / D / V présentes : cartes de règles.
2. Sinon, publics visés présents (« À qui s'adresse ce document ») : cartes de publics.
3. Sinon : aucune carte.

**Cartes de règles** : « Permission » (P, jauge sur 4 crans), « Déclaration » (D, sur 3), « Données » (V, sur 3). Chaque carte montre le libellé, le code et la jauge, le niveau en clair (« Autorisée, avec limites ») et la phrase d'explication aujourd'hui cachée dans l'infobulle, visible en clair.

**Échelle monochrome** : crans remplis à la couleur d'encre, vides à la couleur de filet. Plus de jaune, rouge ou vert sur ces niveaux, pour éviter une lecture « bon / mauvais ».

**Valeurs manquantes** : bordure pointillée, valeur « En attente », pas de jauge (un niveau zéro serait lu comme « rien n'est exigé »).

**Cartes de publics** (cadres officiels) : une carte par public (« Élèves et étudiants · 3 »), un intitulé court et deux orientations au maximum.

### Colonne de droite (actions)

- **Aperçu de la page 1** (environ 168 px de haut, recadré sur le haut avec un fondu). Légende « Aperçu, page 1 · PDF · n pages ». Un clic ouvre le PDF. Sans fichier ni capture : aplat neutre « Aperçu indisponible ».
- **« Consulter la source »** : bouton principal orange.
- **« Télécharger le PDF »** : bouton secondaire unique qui remplace « Télécharger le document » et « PDF archivé ». Voir la règle ci-dessous.
- Supprimer l'encadré jaune « Version archivée ».
- **Outils** : « Comparer », « Citer », « Suivre » en grille de trois, même style, comportements inchangés.
- **« Signaler une erreur »** en petit, centré.

### Règle de téléchargement

Constat sur l'API : `/api/policies/:id/download` sert le document stocké, `/api/policies/:id/download?type=archive_pdf` sert l'archive. Pour la Sorbonne Nouvelle (id 274), les deux renvoient le même objet de stockage (même clé, même SHA-1). Pour l'UNESCO (id 118), la source est une page web : l'archive est une impression de la page (`archives/…/page.pdf`) avec une capture (`?type=archive_screenshot`), différente du PDF stocké.

| Cas | Condition | Affichage |
| --- | --- | --- |
| A | Clé d'archive égale à la clé du document | Bouton seul. Note : « Copie conservée le [date]. Ne remplace pas la source officielle. » |
| B | Archive différente du document | Bouton (document stocké). Note : « Page source archivée le [date]. » Liens « Page archivée (PDF) » et « Capture d'écran ». |
| C | Pas d'archive | Bouton seul. Note : « Fichier fourni par la source. » |
| | Aucun fichier stocké | Pas de bouton. |

### Mobile (moins de 640 px)

- Une colonne, même ordre. Cartes compactes (libellé, code, jauge, valeur, sans phrase d'explication).
- Aperçu déplacé dans la section « Document », plus bas.
- Barre d'actions fixée en bas : « Consulter la source », bouton icône de téléchargement, bouton icône « Plus d'actions » (Comparer, Citer, Suivre, Signaler une erreur).

### Aperçu et logo (données)

- **Aperçu** : rendu de la page 1 en JPEG d'environ 500 px de large, généré à l'import à partir du fichier stocké dans R2 (moins de 20 Ko pour la charte Sorbonne Nouvelle). Pour une source web, réutiliser la capture d'archive. Une génération rétroactive est nécessaire pour les fiches existantes.
- **Logo** : un fichier par établissement, ajouté depuis l'admin par l'équipe éditoriale, réutilisé dans Explorer et Comparer. Par défaut, un monogramme (initiales sur fond neutre).

### Divers

- « CONTRIBUER » dans l'en-tête devient « Contribuer ».
- Respecter les jetons de design et le mode sombre existants, le SEO, les données structurées et l'accessibilité (libellés des boutons icônes, focus visible).
- Aucun tiret cadratin dans les textes visibles.

## Décisions prises

- Doublon de téléchargement : fusion dans le cas A, liens d'archive secondaires dans le cas B.
- Résumé manquant : « Résumé en attente. »
- Cadres officiels : cartes de publics à la place des échelles P / D / V.
- Couleur des niveaux : échelle monochrome.
- Visuels : aperçu de la page 1 et logo ajoutés.

## Point de données à vérifier

La fiche UNESCO « Recommandation sur l'éthique de l'intelligence artificielle » est classée P4 « Interdiction » et D0 « Silence ». Ce texte ne fixe pas de règles de devoirs ou d'examens : le classement mérite une relecture.
