# Northwind — Engineering and Code Review Guidelines

**Document type:** Fictional engineering guideline  
**Version:** 1.0  
**Status:** Sample data for the Recon assessment  
**Owner:** Engineering Lead  
**Last reviewed:** 2 December 2026

## 1. Purpose

These guidelines describe Northwind's normal software development workflow. They support the mandatory requirements in the Release and Deployment Policy; they do not replace that policy.

## 2. Pull requests

- Submit production-bound changes through a pull request.
- Keep a pull request focused and explain its purpose, impact, and testing.
- Do not approve your own pull request.
- Obtain at least one approval from an authorized reviewer before merging, unless a documented emergency exception applies.
- Resolve or explicitly disposition review comments before merging.

## 3. Testing and CI

- Run relevant automated tests before requesting review.
- Required CI checks must pass before merging.
- Investigate failed or flaky checks; do not hide or bypass failures to make a pipeline green.
- A green pipeline confirms only the checks that actually ran. It does not prove that a change is safe, approved, or compliant with every policy.

## 4. Production readiness

Before a production change, the owner should understand:
- What is changing and which services are affected.
- Whether database migrations or customer-visible changes are involved.
- How success will be monitored.
- How to roll back or mitigate the change.
- Whether additional approvals are required by the Release and Deployment Policy.

## 5. Changes to sensitive systems

Changes to payment processing, authentication, authorization, customer data handling, production databases, or core infrastructure should be reviewed by the relevant system owner. Follow the security policy and release policy for additional controls.

## 6. Documentation and learning

Document important operational decisions where the team can find them. When an AI assistant gives advice that conflicts with a written guideline, follow the approved Northwind document and raise the discrepancy with the owner.

## 7. Guideline versus policy

These guidelines describe normal good practice. Mandatory approval rules and restrictions are defined in policy documents. If there is a conflict, follow the more specific approved policy and ask the Engineering Lead to resolve ambiguity.
