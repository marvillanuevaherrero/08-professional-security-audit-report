# Professional Security Audit Report

[![Lab validation](https://github.com/marvillanuevaherrero/08-professional-security-audit-report/actions/workflows/ci.yml/badge.svg)](https://github.com/marvillanuevaherrero/08-professional-security-audit-report/actions/workflows/ci.yml)

A consultancy-style security audit case study for a fictional organization, featuring a versioned evidence register, a risk model, an executive report, a technical finding register, action plan, and a reproducible report generator.

**Author:** Mar Villanueva Herrero · Cybersecurity engineering portfolio

## Scope and evidence

This is an independent, reproducible training project. All supplied organizations, accounts, hostnames, application records and telemetry are fictional. Use the tools only on your own systems or with written authorization. Sample outputs are generated from the included fixtures; they are not claims of a client engagement, production penetration test, or certification.

## Architecture — Evidence-driven audit

```mermaid
flowchart LR
  A[Scope and evidence register] --> B[Validate finding links]
  B --> C[Risk matrix]
  C --> D[Executive and technical report]
  C --> E[Remediation tracker]
```

## Quick start

Requirements: Python 3.10+ (standard library only).

From the repository root:

```bash
python -m src.audit_report fixtures/engagement.json --out reports/example
```

Run the automated checks:

```bash
python -m unittest discover -s tests -v
```

## Repository structure

- `fixtures/engagement.json` — synthetic engagement scope, evidence, findings, and remediation owners.
- `src/` — risk scoring, validation and report/export generation.
- `docs/` — methodology, rules of engagement, evidence-handling and acceptance criteria.
- `reports/example/` — executive/technical report, register and remediation tracker.
- `templates/` — blank reusable evidence and risk-acceptance forms.

## Technical notes

Each finding must refer to an evidence ID and an in-scope asset. Risk = likelihood × impact, using a transparent 5×5 qualitative matrix. The report translates risk into practical remediation owners, target days and acceptance criteria.

## Example outcome

5 fictional findings with evidence links, risk scores, owners, due dates and closure criteria.

See [generated evidence](reports/example/) for the full results.

## Boundaries and limitations

This is a fictional case study, not a client audit, legal compliance attestation, certification or independent third-party opinion. The risk scale is a documented local qualitative model; the findings are illustrative, not verified against a real business.

## Reproducibility

The tracked sample artifacts can be regenerated using the commands above. Keep any real evidence out of public Git history. Do not publish identifying logs, credentials or customer information. The tests verify the implemented behavior, not an external environment.


## License

MIT. See [LICENSE](LICENSE).
