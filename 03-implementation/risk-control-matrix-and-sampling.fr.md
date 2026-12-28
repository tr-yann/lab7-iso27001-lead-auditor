[English version](risk-control-matrix-and-sampling_en.md)

# Matrice des risques et contrôles et guide d'échantillonnage d'audit

## Objet et statut

Ce guide complète la simulation d'audit interne ISO/IEC 27001:2022 fictive. Il fournit une structure de feuille de travail réutilisable pour relier les objectifs d'audit, les risques, les contrôles, les critères, les preuves, les tests et les conclusions.

Il s'agit d'un exercice illustratif de portfolio. Ce n'est ni un audit réel, ni une évaluation de certification, ni une déclaration de détention d'un titre d'auditeur accrédité.

## 1. Modèle de traçabilité d'audit

Pour chaque domaine audité, consigner :

1. Objectif d'audit.
2. Risque ou situation examinée.
3. Objectif de contrôle.
4. Activité de contrôle et responsable.
5. Critères d'audit et source.
6. Preuves demandées et reçues.
7. Procédure de test et sélection de l'échantillon.
8. Résultat et exceptions.
9. Constat ou conclusion.
10. Action corrective et vérification de suivi.

Une correspondance avec l'Annexe A de l'ISO/IEC 27001 ne prouve pas qu'un contrôle existe ou fonctionne efficacement. L'applicabilité et le traitement doivent être rapprochés de la Déclaration d'applicabilité et du plan de traitement des risques de l'organisation.

## 2. Modèle de matrice des risques et contrôles

| Champ | Information attendue |
| --- | --- |
| Identifiant d'audit | Référence unique |
| Processus ou service | Activité auditée et limites du périmètre |
| Identifiant du risque | Lien vers le registre des risques |
| Identifiant du contrôle | Référence unique |
| Objectif de contrôle | Résultat que le contrôle doit atteindre |
| Description du contrôle | Action réalisée, responsable, fréquence et modalités |
| Responsable du contrôle | Fonction comptable du contrôle |
| Fréquence | À l'événement, quotidienne, hebdomadaire, mensuelle ou autre cadence définie |
| Critères | Politique, contrat, loi, règlement ou norme avec référence précise |
| Preuve | Enregistrement, configuration, ticket, journal, approbation ou corroboration d'entretien |
| Évaluation de la conception | Capacité de la conception à traiter le risque |
| Test de fonctionnement | Vérification du fonctionnement sur la période échantillonnée |
| Résultat | Efficace, partiellement efficace, inefficace ou non testé, avec justification |
| Exception | Situation, population, échantillon et référence de preuve |
| Constat | Identifiant du constat associé, le cas échéant |
| Action | Responsable, échéance, cause racine et méthode de vérification |

## 3. Exemple illustratif

| Champ | Exemple |
| --- | --- |
| Audit | AUD-IAM-01 |
| Processus | Administration des accès privilégiés |
| Risque | RISK-IAM-02 |
| Contrôle | IAM-PRIV-04 |
| Objectif | Limiter les accès privilégiés aux activités d'administration autorisées |
| Activité | Les accès privilégiés sont approuvés, limités dans le temps lorsque possible, journalisés et revus |
| Responsable | Responsable des opérations d'infrastructure |
| Fréquence | À chaque demande, avec revue mensuelle |
| Critères | Politique interne des accès privilégiés et contrôles de l'Annexe A retenus dans la Déclaration d'applicabilité |
| Preuves | Tickets d'approbation, export des groupes privilégiés, journaux d'accès et compte rendu de revue |
| Test de conception | Vérifier les exigences d'approbation, d'expiration, d'accès d'urgence et de revue |
| Test de fonctionnement | Sélectionner un échantillon fondé sur les risques des attributions et révocations de la période |
| Résultat illustratif | Deux des douze attributions échantillonnées ne comportaient pas de preuve d'approbation dans les délais |
| Conclusion | La conception semble adaptée, mais le fonctionnement doit être amélioré. L'échantillon ne permet pas de déduire le taux d'échec de toute la population. |

Le résultat de l'échantillon est fictif et ne doit pas être présenté comme une observation d'audit réelle.

## 4. Approche d'échantillonnage

L'auditeur définit la population avant de sélectionner un échantillon. La feuille de travail doit préciser :
- Source de la population et date d'extraction.
- Période couverte.
- Vérifications d'exhaustivité et d'exactitude.
- Objectif de l'échantillonnage.
- Méthode de sélection et justification.
- Taille de l'échantillon et limites.
- Éléments sélectionnés et références de preuve.
- Exceptions et éventuelle extension des tests.

Approches possibles :
- Test de la population complète lorsque la qualité des données et les outils le permettent.
- Sélection aléatoire lorsque chaque élément doit avoir une chance comparable d'être retenu.
- Sélection fondée sur les risques, ciblant les événements privilégiés, à fort impact ou inhabituels.
- Sélection stratifiée selon les systèmes, sites, catégories d'utilisateurs ou périodes.

Un petit échantillon raisonné peut révéler une exception, mais ne permet pas une extrapolation statistique à toute la population. Une conclusion statistique nécessite un plan d'échantillonnage adapté ainsi que des hypothèses de confiance et de précision définies.

## 5. Qualité des preuves

Évaluer les preuves selon :
- Leur pertinence par rapport à l'objectif et aux critères.
- Leur fiabilité et l'authenticité de la source.
- L'exhaustivité de la population et de la période.
- Leur exactitude et leur reproductibilité.
- Leur actualité.
- Leur intégrité et leur traitement maîtrisé.
- La minimisation et la protection appropriées des données personnelles.

Les entretiens apportent du contexte, mais doivent normalement être corroborés lorsque la conclusion dépend du fonctionnement d'un contrôle. Une capture d'écran peut être insuffisante si le périmètre, la date, l'identité ou l'exhaustivité ne peuvent pas être établis.

## 6. Efficacité de la conception et du fonctionnement

Maintenir deux évaluations distinctes.

**Efficacité de la conception :** si le contrôle était exécuté comme prévu, traiterait-il raisonnablement le risque et les critères retenus ?

**Efficacité opérationnelle :** les preuves appropriées et suffisantes montrent-elles que le contrôle a fonctionné de manière cohérente pendant la période examinée ?

Ne pas déduire l'efficacité opérationnelle de la seule existence d'une politique, d'un entretien ou d'un outil.

## 7. Élaboration d'un constat

Un constat défendable précise :
- Critère : ce qui devrait être en place.
- Situation : ce que montrent les preuves.
- Cause : pourquoi la situation s'est produite, lorsque cela est établi.
- Conséquence ou risque : pourquoi cela importe.
- Action corrective : réponse attendue, responsable et échéance.

Distinguer les faits confirmés des hypothèses. Ne pas attribuer une classification majeure ou mineure sans critères définis et justifiés dans le programme d'audit. L'ISO 19011 fournit des lignes directrices d'audit, mais ne prescrit pas de classification universelle majeure ou mineure.

## 8. Suivi et clôture

La clôture exige davantage qu'une déclaration de la direction indiquant que l'action est terminée. Consigner :
- Action mise en œuvre.
- Preuve examinée.
- Test répété.
- Résultat et problème résiduel.
- Vérificateur et date.
- Décision formelle de clôture.

L'auditeur doit conserver son objectivité et ne pas devenir responsable de l'action corrective de la direction.

## 9. Liste de contrôle qualité

- [ ] Périmètre, critères et objectif explicites.
- [ ] Population et méthode d'échantillonnage documentées.
- [ ] Preuves reliées au contrôle et au test.
- [ ] Conception et efficacité opérationnelle distinguées.
- [ ] Exceptions reproductibles et décrites équitablement.
- [ ] Constats distinguant critères, situation, cause et risque.
- [ ] Informations personnelles et confidentielles minimisées.
- [ ] Tests de suivi justifiant la clôture.
- [ ] Limites et sujets non résolus déclarés.
