# Security Audit Report — AUD-LAB-2026-01

**Organization:** Northstar Training Services (fictional)  
**Report date:** 2026-12-17  
**Prepared by:** Mar Villanueva Herrero  
**Classification:** Public portfolio case study — fictional, synthetic evidence.

## 1. Executive summary

Assess selected identity, web access control, vulnerability-management and detection controls in a fictional isolated lab.

The case study includes 5 findings: 1 critical, 2 high, 2 medium, 0 low.

Highest-priority action: Missing server-side object ownership enforcement (risk 20/25).

Prioritize application authorization, identity hardening, monitoring validation and remediation governance. The conclusions apply only to the illustrative case and do not establish the security or compliance of a real entity.

## 2. Scope and assurance limitations

### In scope
- Identity service (AD-LAB)
- Document service (WEB-LAB)
- Asset inventory and vulnerability process (VM-LAB)
- Detection workflow (SOC-LAB)

### Excluded
- Production infrastructure
- Third-party services
- Legal or regulatory attestation
- Physical security
- Full source-code review

## 3. Methodology

Review fictional records, map observations to in-scope controls, assess likelihood and impact on ordinal 1–5 scales, prioritize remediation, assign ownership and define verification criteria. The scores are a local qualitative model, not CVSS or a compliance verdict.

| Score | Risk band |
|---:|---|
| 20–25 | Critical |
| 12–19 | High |
| 6–11 | Medium |
| 1–5 | Low |

## 4. Finding register

| ID | Finding | Score | Risk | Owner | Target |
|---|---|---:|---|---|---|
| AUD-01 | Missing server-side object ownership enforcement | 20 | Critical | Application engineering | 2026-12-24 |
| AUD-02 | Identity policy requires hardening review | 12 | High | Identity operations | 2027-01-16 |
| AUD-04 | Incomplete detection validation | 12 | High | SOC engineering | 2027-01-16 |
| AUD-03 | Remediation deadlines not consistently recorded | 9 | Medium | Vulnerability management | 2027-01-16 |
| AUD-05 | Privileged account review not documented | 8 | Medium | Identity governance | 2027-02-15 |

## 5. Technical findings

### AUD-01 — Missing server-side object ownership enforcement

Risk: **Critical (20/25)** · Likelihood 4/5 · Impact 5/5

Asset: Document service (WEB-LAB) · Control: Access control

Observation: A fictional authenticated account accessed a record assigned to a different fictional owner.

Evidence: EV-02

Business impact: In a real equivalent service, customers could see information intended for another account.

Recommendation: Implement server-side authorization on every object request; add regression tests for owner, non-owner and unauthenticated contexts.

Accountable owner: Application engineering; due 2026-12-24.

Acceptance criteria: Non-owner requests are denied, owner requests succeed, and automated controls pass.

Status: Open

### AUD-02 — Identity policy requires hardening review

Risk: **High (12/25)** · Likelihood 3/5 · Impact 4/5

Asset: Identity service (AD-LAB) · Control: Authentication

Observation: Fictional policy contains limited minimum length and no lockout threshold.

Evidence: EV-01

Business impact: Weak authentication policy could raise the risk of account compromise in a comparable environment.

Recommendation: Agree on an appropriate password and failure-handling policy, with monitoring and exception governance.

Accountable owner: Identity operations; due 2027-01-16.

Acceptance criteria: Approved settings and test evidence are recorded; authentication and availability impacts reviewed.

Status: Open

### AUD-04 — Incomplete detection validation

Risk: **High (12/25)** · Likelihood 3/5 · Impact 4/5

Asset: Detection workflow (SOC-LAB) · Control: Monitoring and detection

Observation: Two positive synthetic validation cases did not trigger a baseline alert.

Evidence: EV-04

Business impact: Comparable monitoring gaps could delay detection and incident handling.

Recommendation: Tune rules, add missing coverage, verify benign negatives and independent representative data.

Accountable owner: SOC engineering; due 2027-01-16.

Acceptance criteria: Document positive/negative results, alert routing, independent validation and rolling monitoring.

Status: Open

### AUD-03 — Remediation deadlines not consistently recorded

Risk: **Medium (9/25)** · Likelihood 3/5 · Impact 3/5

Asset: Asset inventory and vulnerability process (VM-LAB) · Control: Vulnerability governance

Observation: A high-priority fictional finding has no documented target date.

Evidence: EV-03

Business impact: Untracked exposure can persist beyond the intended remediation period.

Recommendation: Require asset owner, severity, due date, and evidence-based closure in the remediation register.

Accountable owner: Vulnerability management; due 2027-01-16.

Acceptance criteria: All high-priority queue records have owners and dates; exceptions have written approval.

Status: Open

### AUD-05 — Privileged account review not documented

Risk: **Medium (8/25)** · Likelihood 2/5 · Impact 4/5

Asset: Identity service (AD-LAB) · Control: Privileged access

Observation: The fictional privileged account lacks a recorded review.

Evidence: EV-05

Business impact: Privilege can accumulate without accountability.

Recommendation: Assign ownership, confirm business need and schedule recurring review.

Accountable owner: Identity governance; due 2027-02-15.

Acceptance criteria: Review record includes accountable approver, decision, date and next review.

Status: Open

## 6. Remediation roadmap

### Immediate (0–7 days)
- Assign accountable owners, address critical authorization findings, establish controlled retest.

### Near term (8–30 days)
- Review identity safeguards and monitoring; operationalize due dates and closure evidence.

### Follow-up (31–90 days)
- Complete account reviews, validate independent evidence, track residual risk and risk acceptance.

## 7. Evidence register

| ID | Source | Observation | Classification |
|---|---|---|---|
| EV-01 | Illustrative AD policy snapshot | Configured minimum password length 8; lockout disabled. | Synthetic |
| EV-02 | Illustrative local HTTP test transcript | Cross-owner access returned 200 in the baseline fixture. | Synthetic |
| EV-03 | Illustrative vulnerability queue | One high-priority item lacks a recorded remediation deadline. | Synthetic |
| EV-04 | Illustrative detection test matrix | A repeated-failure marker and valid-account marker were missed. | Synthetic |
| EV-05 | Illustrative access-review register | An enabled privileged fixture account lacks a documented owner review. | Synthetic |

## 8. Retest and closure
All findings remain open in this case study. Record the change ticket, retest date, evidence, verifier and owner approval. If risk is accepted, document rationale, compensating controls and expiry.

## 9. Conclusion
The fictional control gaps illustrate how technical observations translate into business risk and accountable action. This report must not be used as evidence of a real audit.
