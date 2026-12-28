# Modèle de référence pour l'audit et l'assurance fondés sur les risques

[English version](risk-based-audit-assurance.en.md)

## Objet et limites

Cette extension bilingue ajoute un modèle de référence Python déterministe au scénario fictif d'audit ISO/IEC 27001:2022. Il s'agit d'un exemple pédagogique, et non d'un outil de gestion d'audit en production, d'un outil de certification, d'un avis juridique ou d'un référentiel de preuves. Utilisez exclusivement des données synthétiques. Le modèle ne démontre la conformité à aucune norme ou réglementation. Les plans d'audit, matrices des risques et contrôles, guides d'échantillonnage, constats et rapports existants restent les dossiers de travail ; le code apporte une logique de notation et de cycle testable indépendamment.

## Modèle de risque

Chaque élément de l'univers d'audit comporte un responsable, une criticité métier, un impact, une vraisemblance, une efficacité des contrôles et une date de dernière assurance. Les notations utilisent une échelle de 1 à 5 ; une date d'assurance absente est considérée comme obsolète.

- Risque inhérent = (impact x vraisemblance / 25) x 100.
- Efficacité des contrôles : 1 (inefficace) à 5 (forte).
- Facteur de contrôle = 0,2 + 0,8 x ((5 - efficacité) / 4).
- Risque résiduel = risque inhérent x facteur de contrôle.

Le facteur varie de 1,0 à 0,2. Des contrôles plus efficaces réduisent le risque résiduel modélisé sans le ramener à zéro. Il s'agit d'une heuristique de priorisation, et non d'une estimation des pertes ou d'un remplacement d'une analyse des risques documentée.

La fraîcheur de l'assurance est séparée : min(âge en jours / seuil, 1) x 100. Les poids par défaut sont de 60 % pour le risque résiduel, 25 % pour la criticité et 15 % pour la fraîcheur ; ils doivent totaliser 100 %. Le seuil par défaut est de 365 jours. Calibrez ces valeurs selon l'univers d'audit et l'appétence au risque. Un audit achevé actualise uniquement la date d'assurance, sans réduire automatiquement les facteurs de risque.

## Cycle d'audit et constats

Les phases progressent séquentiellement : la planification vers le terrain exige périmètre, objectifs, critères et plan approuvé ; le terrain vers la rédaction exige des tests revus et liés à des preuves ; la rédaction vers le rapport exige pour chaque constat un responsable, une échéance, une recommandation de l'auditeur et une réponse consignée de la direction ; le rapport vers le suivi exige un rapport approuvé, une opinion et une conclusion ; le suivi vers la clôture exige une remédiation vérifiée ou une acceptation formelle valide pour chaque constat.

Le modèle distingue les états ouvert, remédiation en attente de validation, remédiation vérifiée et risque accepté. Une remédiation vérifiée exige une preuve de validation. L'acceptation exige un responsable du risque, une justification, une référence d'approbation, un périmètre défini et une date future d'expiration ou de réexamen. La direction reste responsable de l'acceptation ; les auditeurs n'acceptent pas les risques à sa place. Consignez explicitement tout désaccord ou toute absence de réponse ; n'inventez jamais de réponse de la direction.

## Traçabilité et limites

Le mécanisme d'événements crée un historique lié par empreintes. Il peut détecter des modifications incohérentes lorsqu'il est comparé à une copie fiable, mais n'authentifie pas les acteurs, ne fournit pas de non-répudiation, n'empêche pas la réécriture complète du journal et ne protège pas un stockage contrôlé par l'utilisateur. L'identité de l'acteur est fournie par l'appelant. Ce n'est pas une piste d'audit inviolable ni une preuve d'entreprise faisant autorité.

L'import/export JSON utilise un schéma versionné, une limite de 1 Mo, la détection des clés dupliquées, une liste blanche stricte, des contrôles de types et de plages, des dates ISO et des identifiants uniques. Le paquet ne persiste pas les données, ne fournit pas de contrôle d'accès, ne chiffre pas les preuves, ne gère pas la conservation/suppression et ne prend pas en charge plusieurs utilisateurs simultanés. N'intégrez aucune donnée personnelle, aucun secret, aucune configuration de production ni preuve confidentielle dans ce dépôt public. Toute future interface doit utiliser des API DOM sûres et des nœuds texte, sans concaténer de données non fiables dans du HTML ou des gestionnaires en ligne.

Le paquet ne dépend d'aucune bibliothèque tierce à l'exécution. Les outils de validation CI ne signifient pas qu'une future interface web fonctionnera hors ligne.

## Validation

Depuis la racine du dépôt :

```bash
python -m pytest -q
ruff check audit_assurance tests
ruff format --check audit_assurance tests
```

Les tests couvrent le sens des scores, la fraîcheur de l'assurance, les jalons du cycle, les états des constats, l'acceptation du risque, l'actualisation des dates d'assurance, l'import/export JSON strict et la chaîne d'empreintes. Des tests réussis démontrent uniquement ce modèle, pas l'efficacité d'un audit ni la conformité réglementaire.

## Articulation avec le portfolio

Utilisez le Lab 1 pour l'applicabilité DORA/NIS2, le Lab 8 pour la gestion des vulnérabilités, le Lab 11 pour le contexte OT/ICS et le Lab 14 pour la gouvernance informatique d'entreprise. Le Lab 7 reste centré sur la méthodologie d'audit, les preuves, les tests, les constats, l'assurance et le suivi.


## Sortie CSV et rapport prêt à imprimer

L'adaptateur CSV de la bibliothèque standard vérifie l'en-tête exact et les types des lignes. Les exports destinés aux tableurs préfixent par une apostrophe les valeurs textuelles commençant par (=, +, - ou @), afin de réduire le risque d'injection de formules. L'import retire ce préfixe spécifique ; le format JSON reste donc préférable lorsqu'une conservation exacte de ces caractères initiaux est nécessaire. Le CSV ne constitue pas un référentiel de preuves.

`render_audit_report` génère un rapport Markdown déterministe contenant le périmètre, la justification du risque, les procédures, les références de preuves, les constats, les recommandations de l'auditeur, les réponses de la direction, l'opinion, la conclusion et les limites. Les caractères sensibles au balisage sont échappés. Relisez le rapport avant toute diffusion externe et vérifiez que les références de preuves renvoient à des enregistrements autorisés.
