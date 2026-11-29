# DoctorIA : l'IA dans le doctorat

Ce dépôt rassemble les documents de travail liés au projet **DoctorIA**, un projet de recherche de l'Université de Lille qui documente les usages de l'intelligence artificielle par les doctorant·e·s.

Site du projet et questionnaire : https://doctoria.fr/

La présentation ci-dessous reprend les informations publiées sur le site du projet, consulté le 29 novembre 2026. En cas d'écart, le site fait foi.

## Le projet

Les IA génératives interviennent à chaque étape du travail doctoral : état de l'art, collecte et analyse des données, rédaction, diffusion des résultats. Selon le site du projet, ces pratiques amènent à redéfinir les règles de production des thèses et les modalités d'accompagnement des doctorant·e·s, et elles restent peu documentées.

DoctorIA organise un recueil structuré de ces usages à l'échelle du Collège doctoral des Hauts-de-France, en associant les institutions, les encadrant·e·s et les doctorant·e·s.

Trois étapes sont annoncées :

1. **Une enquête** par questionnaire en ligne, anonyme, diffusée à l'ensemble des doctorant·e·s inscrit·e·s au sein du Collège doctoral des Hauts-de-France. Elle s'adresse aussi à celles et ceux qui n'utilisent pas d'outils d'IA. Durée estimée : 10 à 15 minutes.
2. **Une journée d'études** interdisciplinaire, pour analyser collectivement les résultats.
3. **Un livre blanc** qui identifie les nouvelles pratiques et formule des recommandations pour les doctorant·e·s, leurs encadrant·e·s et les institutions de formation doctorale.

Une diffusion du questionnaire par l'ANRT vise par ailleurs les doctorant·e·s sous convention CIFRE ou COFRA.

## Méthodologie de l'enquête

Le projet repose sur une méthodologie mixte, quantitative et qualitative. Le questionnaire comporte quatre rubriques :

1. Profil doctoral et contexte disciplinaire
2. Acculturation et niveau d'aisance avec les IA
3. Parcours d'utilisateur·trice (tâches, outils, fréquence, vérification)
4. Accompagnement, besoins en formation et cadre réglementaire perçu

Détail : https://doctoria.fr/methodologie

## Cadre éthique et données

D'après le site du projet et le formulaire de consentement :

- La participation est anonyme et volontaire.
- Aucune donnée d'identification directe (nom, prénom, adresse de courriel) n'est collectée. Les adresses IP ne sont ni enregistrées ni traitées, et aucun traceur ne relie les réponses à une personne.
- Les croisements de variables ne sont jamais restitués à une granularité qui permettrait une réidentification indirecte (règle du k-anonymat). Sur la page de résultats, le détail est masqué quand le groupe filtré compte moins de 5 personnes.
- Les données brutes sont conservées 10 ans sur les serveurs institutionnels de l'Université de Lille. Seule l'équipe de recherche y a accès.
- Les données agrégées font l'objet de publications ouvertes et d'une restitution publique sur le site.

**Ce dépôt ne contient aucune réponse individuelle à l'enquête.** Les exports bruts ne doivent pas y être versés.

## Contenu du dépôt

| Dossier | Contenu |
|---|---|
| [`doctoria/`](doctoria/) | [Protocole d'analyse des réponses](doctoria/protocole-analyse-doctoria.md) : méthode proposée pour analyser l'enquête, sur le modèle de l'étude d'Anthropic *AI for scientific discovery: how researchers use Claude* (novembre 2026), avec une lecture par le cadre des 4D (AI Fluency). Document de travail, à valider par l'équipe du projet. |
| [`chartes-ia-universites/`](chartes-ia-universites/) | Recensement des chartes, recommandations et guides publiés depuis 2023 par les universités françaises sur l'usage de l'IA, avec un repérage des textes qui portent sur le doctorat. Voir le [README du dossier](chartes-ia-universites/README.md), la [synthèse sur le doctorat](chartes-ia-universites/SYNTHESE-DOCTORAT.md) et le [tableau](chartes-ia-universites/TABLEAU.md). |
| [`.github/workflows/`](.github/workflows/) | Workflow de téléchargement des documents recensés. |

Ces documents sont des travaux en cours. Ils n'engagent pas l'Université de Lille ni les partenaires du projet tant qu'ils n'ont pas été validés par l'équipe de recherche.

## Équipe du projet

Telle que présentée sur le site :

- **Patrice de La Broise** (Université de Lille, laboratoire GÉRiiCO), responsable scientifique
- **Madeleine Géroudet** (Université de Lille, Service Commun de Documentation), co-porteuse du projet
- **Julien Alvarez** (Université de Lille, laboratoire GÉRiiCO), co-porteur du projet
- **Laurence Crohem** (Université de Lille, Service Commun de Documentation)
- **Tarik Hennen** (IHECS / Cercle IA), ingénierie de recherche
- **Emma Sahraoui** (Université de Lille, Service Commun de Documentation)
- **Fabien Wille** (Université de Lille, laboratoire GÉRiiCO), directeur

Avec la participation de Consulid, cabinet conseil des doctorant·e·s de l'Université de Lille.

## Partenaires institutionnels

- **GÉRiiCO** : laboratoire de recherche en sciences de l'information et de la communication de l'Université de Lille, co-porteur du projet.
- **SCD, Université de Lille** : Service Commun de Documentation, co-porteur du projet.
- **Collège doctoral des Hauts-de-France** : structure fédératrice des écoles doctorales de la région, partenaire institutionnel de l'étude.
- **Fondation de l'Université de Lille** : soutien au financement et au développement du projet.
- **ANRT** : soutien et diffusion du questionnaire auprès des doctorant·e·s CIFRE et COFRA.

## Contact

Pour toute question sur le projet, la méthodologie ou les résultats, les coordonnées de l'équipe de recherche figurent sur la page https://doctoria.fr/a-propos

Ce dépôt est maintenu par Tarik Hennen.

## Licence

Le code et les textes produits pour ce dépôt sont diffusés sous licence MIT (voir [`LICENSE`](LICENSE)).

Les documents copiés dans `chartes-ia-universites/documents/` sont des textes publiés par des établissements et organismes tiers. Ils sont conservés ici à des fins de référence et restent soumis aux conditions fixées par leurs éditeurs.
