# Evidence provenance and integrity manifest / Registre de provenance et d'intégrité des preuves

## Purpose / Objectif

The evidence manifest records the provenance metadata and SHA-256 digest of an audit evidence object that remains stored in an organisation-approved evidence repository. The model stores no evidence payload. It supports repeatable evidence reference, integrity comparison and audit workpaper traceability.

Le registre consigne les métadonnées de provenance et l'empreinte SHA-256 d'un élément de preuve qui demeure stocké dans un référentiel approuvé par l'organisation. Le modèle ne stocke aucun contenu probant. Il facilite la référence reproductible, le contrôle d'intégrité et la traçabilité des dossiers de travail d'audit.

## Required metadata / Métadonnées obligatoires

- Unique evidence identifier and control reference.
- Source system, accountable collector and timezone-aware collection timestamp.
- Media type, information classification and retention end date.
- SHA-256 digest of the collected bytes.
- Optional limitations statement.

- Identifiant unique de preuve et référence du contrôle.
- Système source, collecteur responsable et horodatage de collecte avec fuseau.
- Type de média, classification de l'information et date de fin de conservation.
- Empreinte SHA-256 des octets collectés.
- Mention facultative des limites.

## Operating procedure / Procédure opérationnelle

1. Obtain authorisation and confirm audit scope, purpose, evidence owner and handling requirements.
2. Collect evidence using an approved method and record source, collector and timestamp.
3. Calculate the digest from the exact collected bytes. Do not transform, redact or re-encode the evidence before hashing unless the transformation is separately documented as a derivative.
4. Store the evidence in the approved repository with access controls, retention and deletion rules.
5. Store the manifest in the audit workpapers and reference the repository object identifier. Avoid embedding sensitive content or secrets in the manifest.
6. Recalculate the digest before review or transfer and compare it with the recorded value. Record any mismatch as an evidence-integrity exception and investigate.

1. Obtenir l'autorisation et confirmer le périmètre, la finalité, le propriétaire de la preuve et les règles de traitement.
2. Collecter la preuve selon une méthode approuvée et consigner la source, le collecteur et l'horodatage.
3. Calculer l'empreinte sur les octets exacts collectés. Ne pas transformer, expurger ou réencoder la preuve avant le calcul, sauf si la transformation est documentée séparément comme élément dérivé.
4. Conserver la preuve dans le référentiel approuvé avec contrôles d'accès, règles de conservation et de suppression.
5. Conserver le manifeste dans le dossier d'audit et référencer l'identifiant de l'objet dans le référentiel. Ne pas intégrer de contenu sensible ou de secrets dans le manifeste.
6. Recalculer l'empreinte avant revue ou transfert et la comparer à la valeur enregistrée. Consigner toute divergence comme exception d'intégrité et l'examiner.

## Assurance limitations / Limites d'assurance

A matching digest demonstrates only that the bytes presented for comparison match the recorded digest. It does not prove that the source was genuine, that collection was authorised, that the collector is who they claim to be, that the evidence is complete, that timestamps are trustworthy, or that the evidence is admissible. A SHA-256 digest is not a digital signature, trusted timestamp, immutable storage control or chain-of-custody system.

Une empreinte concordante démontre uniquement que les octets comparés correspondent à l'empreinte enregistrée. Elle ne prouve ni l'authenticité de la source, ni l'autorisation de collecte, ni l'identité du collecteur, ni l'exhaustivité de la preuve, ni la fiabilité des horodatages, ni l'admissibilité de la preuve. Une empreinte SHA-256 n'est ni une signature électronique, ni un horodatage qualifié, ni un mécanisme de stockage immuable, ni un système complet de chaîne de conservation.

The organisation must separately provide identity assurance, access control, secure logging, retention enforcement, key management where encryption is used, trusted time sources and documented custody transfers.

L'organisation doit mettre en place séparément l'assurance d'identité, le contrôle d'accès, la journalisation sécurisée, l'application des durées de conservation, la gestion des clés en cas de chiffrement, des sources de temps fiables et la documentation des transferts de garde.

## Data protection / Protection des données

Evidence may contain personal data, commercially sensitive information or security details. Apply data minimisation, purpose limitation, access restrictions, secure transfer, retention schedules and approved deletion. The manifest itself should use references rather than duplicate the evidence.

Les preuves peuvent contenir des données personnelles, des informations commercialement sensibles ou des détails de sécurité. Appliquer la minimisation, la limitation des finalités, les restrictions d'accès, le transfert sécurisé, les durées de conservation et la suppression approuvée. Le manifeste doit privilégier les références plutôt que dupliquer les preuves.
