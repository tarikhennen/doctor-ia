# Instructions pour l'agent Replit de l'Observatoire IA & Enseignement

À coller tel quel dans l'agent Replit du projet education.lecercle.ai.

---

Je veux ajouter une recherche sémantique sur le texte intégral des documents de l'Observatoire. Avant de modifier quoi que ce soit, réponds d'abord à ces questions puis attends ma validation :

1. Quelle base de données utilise l'application (Postgres Replit, Neon, autre) et l'extension pgvector est-elle disponible ?
2. Quel fournisseur d'IA est déjà configuré pour l'analyse des documents (Gemini, OpenAI, autre) et sous quel nom de secret ?
3. Où est stocké le texte extrait des PDF lors de l'analyse ? Est-il conservé en base ou seulement envoyé au modèle ?
4. Quel est le compte Cloudflare et le compartiment R2 utilisés pour les documents, et quels secrets y donnent accès ?

Ensuite, voici ce que je souhaite :

**Stockage**
- Garder les PDF dans R2, sans les déplacer.
- Ajouter dans la base existante une table des passages : identifiant de la politique, rang du passage, texte du passage, numéro de page si disponible, embedding, modèle utilisé, date de calcul.
- Utiliser pgvector avec un index adapté à la recherche par similarité cosinus.

**Calcul des embeddings**
- Pour chaque politique ayant un document dans R2 : lire le PDF, extraire le texte, le découper en passages d'environ 1 000 à 1 200 caractères avec un léger chevauchement, en respectant les paragraphes.
- Calculer les embeddings avec le fournisseur déjà configuré, en choisissant un modèle multilingue (le corpus est surtout en français, avec de l'anglais). Indiquer le modèle et sa dimension avant de lancer.
- Préfixer chaque passage par le nom de l'établissement et le titre du document pour améliorer la recherche.
- Créer une route d'administration, protégée par le jeton admin existant, qui calcule ou recalcule les embeddings d'une politique ou de toutes celles qui n'en ont pas encore. Elle doit être idempotente et reprendre là où elle s'est arrêtée.
- Calculer automatiquement les embeddings à chaque nouvel envoi de PDF, comme c'est déjà le cas pour l'analyse.

**Recherche**
- Ajouter une route publique de recherche : elle reçoit une question en texte libre et des filtres optionnels (pays, type de document, niveau, type d'émetteur), et renvoie les passages les plus proches avec le titre, l'établissement, le lien vers la fiche et un score.
- Ajouter dans la page Explorer un champ « Rechercher dans le texte des documents » qui affiche les passages trouvés, avec le passage mis en avant et un lien vers la fiche.

**Contraintes**
- Ne rien supprimer ni modifier dans les tables et les fiches existantes.
- Lancer d'abord le calcul sur 3 politiques, me montrer le résultat d'une recherche test (par exemple « déclaration de l'usage de l'IA dans la thèse »), puis attendre mon accord avant de traiter toute la base.
- M'indiquer le coût estimé du calcul pour l'ensemble des documents avant de le lancer.
- Par ailleurs, le jeton admin actuel est une valeur de développement par défaut : propose-moi de le remplacer par une valeur longue et aléatoire.
