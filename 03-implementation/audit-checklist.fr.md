[Read in English](audit-checklist_en.md) | Version Française

# Checklist d'audit ISO 27001:2022

**Instructions à l'auditeur :** utiliser cette checklist comme point de départ, et non comme une liste fixe de preuves obligatoires. Déterminer les critères, le périmètre, l'échantillonnage et la profondeur de l'audit en fonction du programme d'audit, des risques, de la maturité des processus et des preuves disponibles. Corroborer les entretiens par des documents ou observations lorsque cela est pertinent. Protéger les données personnelles et confidentielles.

## Clause 6 : Planification (gestion des risques)

- [ ] **6.1.2 Évaluation des risques :** l'organisation a-t-elle défini et appliqué un processus d'évaluation des risques comprenant des critères d'acceptation et des résultats reproductibles ?
- [ ] **6.1.3 Traitement des risques :** l'organisation a-t-elle sélectionné les options de traitement, déterminé les mesures nécessaires, établi une Déclaration d'applicabilité (SoA) et élaboré un plan de traitement des risques ?
- [ ] **Exemples de preuves :** méthodologie et critères approuvés, registre des risques à jour, décisions des propriétaires de risques, actions de traitement, SoA et justifications documentées de l'inclusion ou de l'exclusion de mesures.
- **Note d'audit :** l'ISO/IEC 27001 n'impose ni EBIOS RM ni un cycle universel d'approbation de 12 mois. Évaluer si la méthode et la fréquence de revue retenues sont adaptées, appliquées et étayées par des enregistrements.

## A.5.15 : Contrôle d'accès

- [ ] **Politique et responsabilités :** le contrôle d'accès repose-t-il sur des règles approuvées, des responsabilités attribuées et des circuits d'approbation définis ?
- [ ] **Moindre privilège :** les droits sont-ils accordés, modifiés, revus et retirés selon les besoins métier et les risques ?
- [ ] **Exemples de preuves :** demandes et approbations d'accès, comptes rendus de revues périodiques, définitions de rôles/groupes, échantillons des processus d'arrivée-mobilité-départ et preuves de révocation.
- **Exemple d'échantillonnage :** sélectionner un départ récent ou un changement de fonction et retracer la demande, l'approbation, la suppression des droits et les preuves système correspondantes. Un entretien avec les RH peut aider à identifier l'échantillon, mais ne constitue pas à lui seul une preuve suffisante.
- **Note d'audit :** une revue trimestrielle et un export Active Directory sont des sources de preuve possibles, et non des exigences universelles. Utiliser les sources d'identité faisant autorité dans l'environnement audité et évaluer si la périodicité des revues est fondée sur les risques.

## A.8.2 : Droits d'accès privilégiés

- [ ] **Restriction :** les droits privilégiés sont-ils autorisés, limités, surveillés et revus ?
- [ ] **Séparation des usages :** les activités administratives sont-elles suffisamment séparées des activités utilisateur courantes, compte tenu du système et du modèle de menace ?
- [ ] **Exemples de preuves :** inventaire des rôles privilégiés, responsables nommés, justifications, approbations, contrôles d'authentification, journaux d'activité et comptes rendus de revue.
- **Note d'audit :** ne pas supposer qu'un nombre fixe d'administrateurs ou une architecture de comptes particulière est obligatoire. Évaluer la conception documentée du contrôle et les preuves de son fonctionnement.

## A.8.15 : Journalisation

- [ ] **Couverture des événements :** les événements pertinents sont-ils identifiés, générés, conservés et examinés selon les besoins métier, de sécurité et les exigences légales ?
- [ ] **Protection et accès :** les journaux sont-ils protégés contre les accès non autorisés, l'altération, la perte et la suppression prématurée ?
- [ ] **Exemples de preuves :** politique de journalisation, configuration système, paramètres de conservation, permissions d'accès, comptes rendus de surveillance, investigations d'alertes et tests de restauration ou d'intégrité lorsque cela est pertinent.
- **Note d'audit :** le stockage immuable est une mesure de protection possible, et non une mise en œuvre universellement imposée. Évaluer si les contrôles retenus assurent une protection et une traçabilité adaptées.

## A.8.8 : Gestion des vulnérabilités techniques

- [ ] **Identification et évaluation :** les vulnérabilités techniques sont-elles identifiées, évaluées au regard de l'exposition et de l'impact métier, priorisées et attribuées ?
- [ ] **Traitement et vérification :** les corrections, mesures d'atténuation, dérogations et risques en retard sont-ils suivis jusqu'à leur clôture et vérifiés de manière indépendante lorsque cela est pertinent ?
- [ ] **Exemples de preuves :** inventaire des actifs, rapports de vulnérabilités, priorisation fondée sur les risques, tickets de remédiation, approbations de dérogation et preuves de contre-vérification.
- **Note d'audit :** Nessus est un exemple d'outil de scan, et non une exigence. Un rapport de scan ne démontre pas à lui seul l'efficacité de la gestion des vulnérabilités.

## Consignation des résultats d'audit

Pour chaque échantillon, consigner le critère, la référence de la preuve, la justification de l'échantillonnage, le résultat, les limites et les suites nécessaires. Distinguer une lacune de conception du contrôle, une lacune de mise en œuvre et une défaillance de son efficacité opérationnelle. Ne relever une non-conformité que si les preuves d'audit démontrent un écart à une exigence applicable ; consigner séparément les observations et pistes d'amélioration.

