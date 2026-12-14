[🇬🇧 Read in English](soc2-trust-services-mapping_en.md) | 🇫🇷 Version Française

# Correspondance SOC 2 Trust Services Criteria et ISO 27001

## Objectif
Ce document met en correspondance les contrôles de l’Annexe A de l’ISO/IEC 27001:2022 avec les Trust Services Criteria (TSC) SOC 2 pour l’assurance client, la préparation d’audit et la réutilisation des preuves.

## Catégories TSC SOC 2
- Sécurité (Common Criteria)
- Disponibilité
- Intégrité du traitement
- Confidentialité
- Vie privée

## Points clés de correspondance

| TSC SOC 2 | ISO 27001:2022 Annexe A | Exemples de preuves |
|---|---|---|
| CC6 Accès logique et physique | A.5.15, A.8.2, A.8.3, A.8.5 | Revues d’accès, exports IAM, MFA, logs d’accès privilégiés |
| CC7 Opérations système | A.8.15, A.8.16, A.8.8 | Tableaux SIEM, scans de vulnérabilités, SLA de patch, tickets incidents |
| CC8 Gestion du changement | A.8.25, A.8.32 | Tickets de changement, approbations de pull request, logs CI/CD |
| CC9 Atténuation des risques | A.5.7, A.8.8, A.5.19 | Registre des risques, évaluations fournisseurs, plans de remédiation |
| A1 Disponibilité | A.5.29, A.5.30, A.8.13, A.8.14 | PCA/PRA, tests de restauration, preuves RTO/RPO |
| C1 Confidentialité | A.8.12, A.8.24 | Configurations de chiffrement, règles DLP, classification |
| P1 Vie privée | A.5.34, A.8.11 | Mentions de confidentialité, AIPD, durées de conservation |

## Gestion des preuves
- Tenir une matrice contrôle-preuve : ID contrôle, type de preuve, propriétaire, fréquence, dépôt.
- Séparer les preuves ponctuelles et les preuves de période.
- Utiliser les preuves d’audit interne ISO 27001 comme base ; les adapter à la période et à l’échantillonnage SOC 2.

## Types de rapport SOC 2
- Type I : conception à un instant donné.
- Type II : conception et efficacité opérationnelle sur une période.

## Usage pour l’assurance client
- Répondre aux questionnaires de sécurité et demandes de due diligence.
- Fournir descriptions de contrôles, synthèses de preuves et statut de remédiation ; ne pas divulguer les logs bruts sensibles sans NDA.
