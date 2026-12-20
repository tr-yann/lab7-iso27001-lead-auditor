[Version française](risk-control-matrix-and-sampling_fr.md)

# Risk and Control Matrix and Audit Sampling Guide

## Purpose and status

This guide extends the fictional ISO/IEC 27001:2022 internal audit simulation. It provides a reusable workpaper structure for linking audit objectives, risks, controls, criteria, evidence, tests and conclusions.

This is an illustrative portfolio exercise. It is not a real audit, certification assessment or representation that the author holds an accredited auditor credential.

## 1. Audit traceability model

For each audit area, record:

1. Audit objective.
2. Risk or condition being examined.
3. Control objective.
4. Control activity and accountable owner.
5. Audit criteria and source.
6. Evidence requested and received.
7. Test procedure and sample selection.
8. Result and exceptions.
9. Finding or conclusion.
10. Corrective action and follow-up verification.

A control mapping to ISO/IEC 27001 Annex A is not evidence that the control exists or operates effectively. Applicability and treatment should be reconciled with the organisation's Statement of Applicability and risk treatment plan.

## 2. Risk and Control Matrix template

| Field | Required information |
| --- | --- |
| Audit ID | Unique identifier |
| Process or service | Audited activity and boundary |
| Risk ID | Link to risk register |
| Control ID | Unique control reference |
| Control objective | Outcome the control is intended to achieve |
| Control description | What is done, by whom, when and how |
| Control owner | Accountable role |
| Frequency | Event-driven, daily, weekly, monthly or other defined cadence |
| Criteria | Policy, contract, law, regulation or standard and exact reference |
| Evidence | Record, configuration, ticket, log, approval or interview corroboration |
| Design assessment | Whether the control design addresses the stated risk |
| Operating test | Whether the control operated during the sample period |
| Result | Effective, partially effective, ineffective or not tested, with rationale |
| Exception | Condition, population, sample and evidence reference |
| Finding | Linked finding identifier, if applicable |
| Action | Owner, due date, root cause and verification method |

## 3. Worked illustrative example

| Field | Example |
| --- | --- |
| Audit ID | AUD-IAM-01 |
| Process | Privileged access administration |
| Risk ID | RISK-IAM-02 |
| Control ID | IAM-PRIV-04 |
| Objective | Limit privileged access to approved administrative activity |
| Activity | Privileged access is approved, time-bound where feasible, logged and reviewed |
| Owner | Infrastructure Operations Manager |
| Frequency | Per request, with monthly review |
| Criteria | Internal Privileged Access Standard and applicable Annex A controls selected in the SoA |
| Evidence | Approval tickets, privileged group export, access logs and review record |
| Design test | Confirm approval, expiry, emergency access and review requirements are defined |
| Operating test | Select a risk-based sample of access grants and revocations during the period |
| Illustrative result | Two of twelve sampled grants lacked evidence of timely approval |
| Conclusion | Control design appears adequate, but operation requires improvement. The sample does not establish the rate of failure in the entire population. |

The sample result is fictional and must not be presented as a real audit observation.

## 4. Sampling approach

The auditor should define the population before selecting a sample. The workpaper should record:
- Population source and extraction date.
- Period covered.
- Completeness and accuracy checks.
- Sampling objective.
- Selection method and rationale.
- Sample size and limitations.
- Items selected and evidence references.
- Exceptions and any expanded testing.

Possible approaches include:
- Full-population testing where data quality and tooling permit.
- Random selection where each item should have a comparable chance of selection.
- Risk-based selection focused on privileged, high-impact or unusual events.
- Stratified selection across systems, locations, user types or periods.

A small judgemental sample can identify an exception but does not support a statistical projection to the full population. Statistical conclusions require an appropriate sampling design and defined confidence and precision assumptions.

## 5. Evidence quality

Assess evidence for:
- Relevance to the audit objective and criteria.
- Reliability and source authenticity.
- Completeness of the population and period.
- Accuracy and reproducibility.
- Timeliness.
- Integrity and controlled handling.
- Appropriate minimisation and protection of personal data.

Interviews provide context but should normally be corroborated where a control conclusion depends on operation. Screenshots alone may be insufficient if configuration scope, date, identity or completeness cannot be established.

## 6. Design and operating effectiveness

Keep the two assessments separate.

**Design effectiveness:** If performed as documented, would the control reasonably address the stated risk and meet the selected criteria?

**Operating effectiveness:** Is there sufficient appropriate evidence that the control operated consistently during the period under review?

Do not infer operating effectiveness from a policy document, a single interview or the existence of a tool.

## 7. Finding development

A defensible finding should state:
- Criteria: what should be in place.
- Condition: what the evidence shows.
- Cause: why the condition occurred, where established.
- Consequence or risk: why it matters.
- Corrective action: the expected response, with ownership and due date.

Separate confirmed facts from assumptions. Do not assign major or minor grading unless the audit programme defines and justifies its grading criteria. ISO 19011 provides audit guidance but does not prescribe a universal major/minor classification scheme.

## 8. Follow-up and closure

Closure requires more than a management statement that an action is complete. Record:
- Action implemented.
- Evidence inspected.
- Test repeated.
- Result and residual issue.
- Reviewer and date.
- Formal closure decision.

The auditor should remain objective and avoid taking ownership of management's corrective action.

## 9. Workpaper quality checklist

- [ ] Scope, criteria and objective are explicit.
- [ ] Population and sample method are documented.
- [ ] Evidence is linked to the control and test.
- [ ] Design and operating effectiveness are distinct.
- [ ] Exceptions are reproducible and fairly described.
- [ ] Findings distinguish criteria, condition, cause and risk.
- [ ] Personal and confidential information is minimised.
- [ ] Follow-up testing supports closure.
- [ ] Limitations and unresolved matters are disclosed.
