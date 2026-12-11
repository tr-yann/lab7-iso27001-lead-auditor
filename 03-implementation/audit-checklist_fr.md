[🇬🇧 Read in English](audit-checklist_en.md) | 🇫🇷 Version Française

# Checklist d'Audit ISO 27001:2022

**Instructions pour l'Auditeur :** Pour chaque contrôle, demandez au propriétaire du processus des preuves. N'acceptez pas les assurances verbales sans documentation.

## Clause 6 : Planification (Gestion des Risques)
- [ ] **6.1.2 Évaluation des Risques :** L'organisation a-t-elle défini une méthodologie d'évaluation des risques ? (Vérifier : Document de méthodologie EBIOS RM).
- [ ] **6.1.3 Traitement des Risques :** Y a-t-il une Déclaration d'Applicabilité (SoA) ? Justifie-t-elle pourquoi certains contrôles ont été exclus ? (Vérifier : Document SoA).
- [ ] **Preuve requise :** Registre des risques approuvé par la direction au cours des 12 derniers mois.

## A.5.15 : Contrôle d'Accès
- [ ] **Politique :** Y a-t-il une politique de contrôle d'accès approuvée ?
- [ ] **Moindre Privilège :** Les droits d'accès des utilisateurs sont-ils revus périodiquement ? (Vérifier : Dernier rapport de revue d'accès trimestrielle).
- [ ] **Preuve requise :** Export Active Directory montrant les utilisateurs et leurs groupes assignés.
- **Test :** Demandez au Directeur RH si un employé récemment parti a toujours accès. (Simulé).

## A.8.2 : Droits d'Accès Privilégiés
- [ ] **Restriction :** L'utilisation des privilèges administratifs est-elle restreinte et contrôlée ?
- [ ] **Ségrégation :** Les comptes admin sont-ils séparés des comptes utilisateurs standard pour les tâches quotidiennes ?
- [ ] **Preuve requise :** Liste de tous les Domain Admins et la justification de chacun.

## A.8.15 : Journalisation
- [ ] **Journaux d'Événements :** Les journaux d'événements sont-ils produits et conservés ? (Vérifier : Tableau de bord SIEM).
- [ ] **Protection :** Les journaux sont-ils protégés contre les altérations ? (Vérifier : Les journaux sont-ils envoyés vers un stockage immuable ou un système de gestion des logs séparé ?).
- [ ] **Preuve requise :** Capture d'écran de la configuration du système de journalisation (ex: Wazuh/ELK).

## A.8.8 : Gestion des Vulnérabilités Techniques
- [ ] **Patching Rapide :** Y a-t-il un processus pour identifier et corriger les vulnérabilités en temps voulu ? (Vérifier : Politique de gestion des vulnérabilités).
- [ ] **Preuve requise :** Un rapport de scan de vulnérabilités récent (ex: Nessus) et les tickets de remédiation créés à partir de celui-ci.

