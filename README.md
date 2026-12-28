# Harmattan Employee Inquiry Triage

> Synthetic learning project. Built with synthetic data only to learn HR operations workflows. No real employee, payroll or company data is used, and this is not production HR software.

## Purpose

Classifies employee and manager inquiries by topic, priority and confidentiality, routing payroll, contract, policy and access questions to the right owner with an SLA.

## Run

```bash
python3 main.py
make test
```

## Design

```mermaid
flowchart LR
    A[Synthetic HR input] --> B[Validation and rules]
    B --> C[Prioritised actions]
    C --> D[Dashboard or tracker output]
    B --> E[Audit notes]
```

## Notes

- Confidentiality first, outputs use identifiers and categories rather than sensitive detail.
- Rules are explicit and testable, so HR, Legal, Finance and Talent Acquisition reviewers can challenge them.
- Designed to complement Google Sheets and no code automation, not to replace an HRIS.
