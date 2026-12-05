# Northwind — Access Control Policy

**Document type:** Fictional company policy  
**Version:** 1.0  
**Status:** Sample data for the Recon assessment  
**Owner:** Security Owner  
**Approver:** CTO  
**Last reviewed:** 2 December 2026

## 1. Purpose and scope

This policy defines basic access expectations for Northwind applications, cloud environments, source repositories, and production systems.

## 2. Core principles

- Grant the minimum access required for a person's current responsibilities.
- Use individual accounts; shared personal accounts are not permitted.
- Use multi-factor authentication where supported and required by the service.
- Keep access requests and approvals traceable.
- Remove or adjust access when a person's role changes or their engagement ends.

## 3. Requesting access

An employee requesting access must state:
- The system or resource required.
- The business reason.
- The level of access needed.
- The expected duration, if temporary.

The relevant system owner or authorized manager must approve the request before access is granted. Production access requires explicit approval from the system owner and must be limited to the task.

## 4. Privileged and production access

- Production administrator access is restricted to authorized personnel.
- Use elevated privileges only when necessary.
- Do not use production access for routine development or experimentation.
- Do not share credentials or bypass access controls.
- Record material changes to privileged access.

## 5. Reviews and revocation

System owners should periodically review access and remove permissions that are no longer needed. Temporary access should expire or be reviewed at the agreed time.

## 6. Recon limitations

Recon must not claim that a person is authorized unless it can verify their identity, role, and current permissions against an authoritative access system. A statement in a chat conversation is not proof of authorization.
