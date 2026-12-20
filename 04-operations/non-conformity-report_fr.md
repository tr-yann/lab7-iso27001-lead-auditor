[Read in English](non-conformity-report_en.md) | Version Française

# Registre des Non-Conformités

**Période d'audit illustrative :** cinq jours d'audit ; les dates réelles sont à convenir avec l'audité et à consigner dans le programme d'audit approuvé.
**Auditeur Principal :** Auditeur principal (simulation)

> Scénario fictif de formation. Les entités, références de preuves et constats sont illustratifs ; il ne s'agit pas d'un rapport d'audit réel.

## Constat 1 : Non-Conformité Majeure (MNC)
- **Contrôle :** A.8.2 (Droits d'Accès Privilégiés)
- **Constat :** Trois administrateurs IT utilisent leurs comptes Domain Admin pour les tâches quotidiennes (consultation d'emails, navigation web) au lieu d'utiliser des comptes standard séparés.
- **Preuve :** référence de preuve illustrative IAM-LOG-014 : un échantillon d'événements d'authentification simulés montre l'utilisation de comptes privilégiés pour des sessions interactives de navigation web et de messagerie. Dans un audit réel, préserver la source, l'horodatage, la méthode d'échantillonnage et l'intégrité ; expurger les identifiants utilisateurs et données personnelles du rapport.
- **Risque :** si un compte privilégié est compromis pendant une activité courante, l'attaquant peut hériter de ses permissions élevées et obtenir un accès étendu au domaine. L'impact dépend des privilèges effectifs du compte et des contrôles en place.
- **Action Corrective Requise :** Fournir des comptes nominatifs distincts, standard et privilégiés ; interdire l'usage des sessions privilégiées pour la messagerie et la navigation courantes ; mettre en place une élévation temporaire lorsque cela est possible ; limiter les accès privilégiés à des postes d'administration durcis et approuvés ; réexaminer les appartenances aux groupes et surveiller les activités privilégiées. Vérifier l'efficacité par un nouvel échantillonnage.

## Constat 2 : Non-Conformité Mineure (mNC)
- **Contrôle :** A.8.15 (Journalisation)
- **Constat :** La plateforme pare-feu conserve les journaux consultables pendant 30 jours, alors que la norme interne approuvée de journalisation et de surveillance exige 12 mois pour cette catégorie. Dans ce scénario, l'écart relève de la politique interne ; DORA ne fixe pas une durée universelle d'un an pour tous les journaux TIC.
- **Preuve :** La capture d'écran de la configuration du pare-feu montre un paramètre de rétention de 30 jours.
- **Risque :** Réduction de la capacité à enquêter sur des incidents au-delà de la période de consultation définie par l'organisation. Évaluer les besoins métier, juridiques, réglementaires et forensiques réels, ainsi que l'intégrité, les restrictions d'accès et la suppression contrôlée des journaux.
- **Action Corrective Requise :** Réconcilier la norme de conservation avec l'analyse de risques documentée et les obligations applicables ; appliquer la durée approuvée sur le pare-feu ou la plateforme centralisée ; tester la restitution, la protection de l'intégrité et la suppression autorisée. Le transfert vers un SIEM ne prouve pas, à lui seul, la conservation.

## Constat 3 : Opportunité d'Amélioration (OFI)
- **Contrôle :** A.7.4 (Surveillance de la Sécurité Physique)
- **Constat :** Le système CCTV conserve les images pendant sept jours. L'audit n'a pas établi d'exigence universelle de 30 jours ; il convient d'évaluer si cette durée est suffisante au regard du modèle de menace du site, du délai de détection des incidents, des règles de confidentialité et du calendrier de conservation documenté.
- **Preuve :** Entretien avec le Responsable des Installations.
- **Risque :** Si une intrusion physique se produit, les preuves pourraient être écrasées avant le début de l'enquête.
- **Action Corrective Requise :** Déterminer et documenter une durée de conservation proportionnée au regard du modèle de menace du site, des délais de détection et d'enquête, des exigences applicables en matière de protection des données et du calendrier de conservation approuvé. Adapter la capacité du NVR uniquement si l'évaluation documentée le justifie.


