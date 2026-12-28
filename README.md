# Lab 7: ISO 27001 Lead Auditor Simulation

[English](#english-version) | [Français](#french-version)

<a id="english-version"></a>

English Version (Scroll down for French Version)

## Business Problem
This fictional audit-training scenario assumes an organisation has implemented an Information Security Management System (ISMS) and claims conformity with ISO/IEC 27001:2022. Before an external certification audit, the exercise develops an internal audit approach to identify potential gaps, nonconformities and opportunities for improvement. The examples are not findings from a real organisation.

## Key Features
- **Audit Methodology:** A clear methodology based on ISO 19011 (Guidelines for auditing management systems).
- **Audit Plan:** A structured schedule of interviews, document reviews, and technical checks.
- **Audit Checklist:** A detailed checklist mapped to ISO 27001:2022 Annex A controls.
- **Non-conformity report:** Illustrative examples of major and minor findings for audit-training purposes; they are not findings from a real organisation.
- **Final Audit Report:** An executive summary for the Board, detailing findings and remediation requirements.

## Repository Structure
- `01-context/`: Business problem and scope of the audit.
- `02-architecture/`: Audit methodology and risk-based approach.
- `03-implementation/`: The audit plan and checklist.
- `04-operations/`: The non-conformity register.
- `05-governance/`: The final audit report.

---

<details>
<summary><b>Cliquez ici pour lire la version française</b></summary>

<br>

<a id="french-version"></a>
# Lab 7 : Simulation d'Audit ISO 27001 Lead Auditor

## Le Problème Métier
Ce scénario fictif de formation à l’audit suppose qu’une organisation a mis en œuvre un système de management de la sécurité de l’information (SMSI) et revendique sa conformité à l’ISO/IEC 27001:2022. Avant un audit de certification externe, l’exercice élabore une démarche d’audit interne visant à identifier les lacunes potentielles, les non-conformités et les axes d’amélioration. Les exemples ne constituent pas des constats issus d’une organisation réelle.

## Fonctionnalités Clés
- **Méthodologie d'Audit :** Une méthodologie claire basée sur l'ISO 19011 (Lignes directrices pour l'audit des systèmes de management).
- **Plan d'Audit :** Un calendrier structuré d'entretiens, de revues documentaires et de vérifications techniques.
- **Checklist d'Audit :** Une checklist détaillée mappée aux contrôles de l'Annexe A de l'ISO 27001:2022.
- **Rapport de Non-Conformité :** Des exemples concrets de non-conformités majeures et mineures.
- **Rapport d'Audit Final :** Un résumé exécutif pour le Conseil, détaillant les constats et les exigences de remédiation.

## Structure du Répertoire
- `01-context/` : Problème métier et périmètre de l'audit.
- `02-architecture/` : Méthodologie d'audit et approche par les risques.
- `03-implementation/` : Le plan d'audit et la checklist.
- `04-operations/` : Le registre des non-conformités.
- `05-governance/` : Le rapport d'audit final.

</details>

## Advanced threat and resilience assurance / Assurance des menaces et de la résilience

- [Advanced threat and resilience assurance (EN/FR)](docs/ADVANCED_THREAT_AND_RESILIENCE_ASSURANCE_EN_FR.md)

## Evidence provenance and integrity

- [Evidence provenance and integrity manifest (EN/FR)](05-governance/evidence-provenance-integrity_en_fr.md)
- The reference model records metadata and SHA-256 digests only. Evidence payloads remain in an approved repository; digest matching is not source authentication or proof of admissibility.

## Audit workpapers and sampling

- [Risk and control matrix and audit sampling guide (EN)](03-implementation/risk-control-matrix-and-sampling_en.md)
- [Matrice des risques et contrôles et guide d'échantillonnage (FR)](03-implementation/risk-control-matrix-and-sampling_fr.md)

## Risk-based audit and assurance reference model

- [Risk-based audit and assurance reference model (EN)](docs/risk-based-audit-assurance_en.md)
- [Modèle de référence pour l'audit et l'assurance fondés sur les risques (FR)](docs/risk-based-audit-assurance_fr.md)
- `audit_assurance/`: deterministic risk scoring, lifecycle gates, strict JSON/CSV import-export, print-ready Markdown report generation and hash-linked event demonstration.
- `tests/test_audit_assurance.py`: automated tests for the reference model.

The reference model is educational and uses synthetic data only. It is not a production audit-management platform, a tamper-proof evidence repository, a certification tool or proof of regulatory compliance.

### Run the reference-model tests

```bash
python -m pytest -q
```
