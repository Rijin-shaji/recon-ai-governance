# Northwind — Production Incident Response Runbook

**Document type:** Fictional operational runbook  
**Version:** 1.0  
**Status:** Sample data for the Recon assessment  
**Owner:** On-call Engineer  
**Approver:** CTO  
**Last reviewed:** 2 December 2026

## 1. Purpose

This runbook describes the initial response to a suspected production incident. It is a sample operational procedure, not a substitute for a live incident-management system.

## 2. Initial response

When a production issue is reported:

1. Confirm the reported impact using approved monitoring and logs.
2. Notify the on-call engineer.
3. If the issue is significant or requires coordinated action, the on-call engineer or Engineering Lead declares an incident and identifies an incident lead.
4. Record the time, symptoms, affected service, customer impact if known, and actions taken.
5. Prioritize customer and system safety over restoring service quickly at any cost.

Do not include credentials or unnecessary customer personal data in incident notes or AI prompts.

## 3. Roles during an incident

- **Incident Lead:** Coordinates response, assigns work, communicates status, and approves emergency changes under the release policy.
- **On-call Engineer:** Investigates operational symptoms, coordinates technical response, and monitors production.
- **Service Owner:** Provides service-specific technical knowledge.
- **Security Owner:** Must be involved when a security event, credential exposure, or suspected data breach is involved.
- **Communications Owner:** Shares approved internal or customer updates when assigned.

One person may temporarily perform more than one role in a small incident, but the incident lead must be clearly identified.

## 4. Emergency changes

An emergency production change must follow the Emergency Releases section of the Release and Deployment Policy.

The incident lead must explicitly approve the emergency change, and the on-call engineer must be informed and involved in coordination. Record the reason, scope, approver, deployment time, validation, and rollback or mitigation plan.

Do not label an ordinary feature release as an emergency merely to bypass a release window or approval.

## 5. Stabilization and recovery

- Prefer the smallest safe mitigation.
- Monitor service health after a change.
- Confirm whether customer impact has stopped or reduced.
- If a change worsens the incident, use the approved rollback or mitigation plan.
- Preserve relevant logs and records according to company procedures.

## 6. After the incident

When service is stable:
- Record a timeline and actions taken.
- Identify follow-up work and owners.
- Conduct a blameless review for significant incidents.
- Update runbooks or policies when the review identifies a real gap.

## 7. Recon limitations

Unless connected to Northwind's live incident system, Recon cannot know whether an incident has been declared, who is currently incident lead, or whether an emergency approval was recorded. It must ask the employee to verify those facts rather than assume them.
