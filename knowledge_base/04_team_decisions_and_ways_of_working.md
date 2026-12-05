# Northwind — Team Decisions and Ways of Working

**Document type:** Fictional decision log  
**Version:** 1.0  
**Status:** Sample data for the Recon assessment  
**Owner:** Engineering Lead  
**Last reviewed:** 2 December 2026

## 1. Purpose

This page records a small set of fictional Northwind engineering decisions. It is intended to give Recon organizational context beyond generic engineering advice.

## 2. Current decisions

### DEC-001 — Friday production release approval

**Decision:** Every Friday production release requires explicit on-call engineer approval before deployment.  
**Reason:** Northwind wants an identified operational owner available for changes made before the weekend.  
**Authority:** CTO, recorded in the Release and Deployment Policy.  
**Status:** Active.

### DEC-002 — CI is not an approval

**Decision:** Passing CI checks does not replace human code review, on-call approval, or other required authorization.  
**Reason:** Automated checks cannot make every operational or business decision.  
**Authority:** Engineering Lead.  
**Status:** Active.

### DEC-003 — Record material approvals

**Decision:** Production approvals must be recorded in the approved release/change record so that the team can audit what was authorized.  
**Reason:** A traceable record avoids ambiguity during incidents and handovers.  
**Authority:** Engineering Lead.  
**Status:** Active.

### DEC-004 — Ask when context is missing

**Decision:** Employees should ask the responsible owner when a policy is missing, unclear, or contradictory rather than assuming that an action is allowed. AI assistants should follow the same principle.  
**Reason:** Confident guesses can create operational and security risks.  
**Authority:** CTO.  
**Status:** Active.

### DEC-005 — AI is an assistant, not an approver

**Decision:** AI tools may explain procedures and help prepare work, but they cannot approve production changes, grant access, or waive policy requirements.  
**Reason:** Accountability remains with authorized employees.  
**Authority:** CTO.  
**Status:** Active.

## 3. Decision precedence

When information conflicts:
1. Follow a current, explicit policy for the relevant situation.
2. Follow a specific, approved, documented exception within its scope and validity period.
3. Use current team decisions and engineering guidelines for matters not covered by policy.
4. If the conflict remains unresolved, pause the consequential action and ask the document owner or CTO.

A casual chat message or an AI-generated answer does not amend an approved policy.

## 4. Change management

The Engineering Lead maintains engineering decisions. The CTO resolves disputes about company-wide policy. Changes should include a decision date, owner, reason, scope, and status. Superseded decisions should be marked as superseded rather than silently deleted.
