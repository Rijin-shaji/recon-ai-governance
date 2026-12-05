# Northwind — Release and Deployment Policy

**Document type:** Fictional company policy  
**Version:** 1.0  
**Status:** Sample data for the Recon assessment  
**Owner:** Engineering Lead  
**Approver:** CTO  
**Last reviewed:** 2 December 2026

## 1. Purpose and scope

This policy defines the minimum checks and approvals required before deploying changes to Northwind production systems. It applies to employees and contractors who propose, approve, or perform production releases.

## 2. Standard production release process

A standard production release must complete all of the following:

1. The change is submitted through a pull request (PR).
2. Required code review is completed by an authorized reviewer who is not the author.
3. Required automated tests and CI checks pass.
4. The release owner confirms the deployment plan and a suitable rollback approach.
5. Any time-specific or risk-specific approval in this policy is obtained.
6. The deployment is performed through the approved deployment process.
7. The outcome is checked and recorded in the release record.

Passing CI alone does not authorize a production deployment.

## 3. Release windows and approvals

### Monday to Thursday

A standard production release may proceed after the standard process above is complete. The release owner must still follow any additional approval requirements for high-risk changes, sensitive systems, or active incidents.

### Friday

A production release on Friday requires explicit approval from the on-call engineer **before deployment**.

- The approval must identify the change or release.
- The approval must be recorded in the approved release or change record.
- A verbal or chat acknowledgement that cannot be verified later is not sufficient evidence for the release record.
- A green CI result does not replace on-call approval.
- If the on-call engineer cannot be reached, the release must be postponed unless the emergency process below is formally invoked.

### Weekends and company holidays

Production releases are normally postponed. An exception requires the emergency release process and approval from the incident lead. The on-call engineer must be involved in operational coordination.

## 4. Emergency releases

An emergency release is permitted only to address an active production incident or an urgent security issue where delaying the change would create greater risk.

Before deployment:

1. An incident must be declared and an incident lead identified.
2. The incident lead must explicitly approve the emergency change.
3. The on-call engineer must be informed and involved in coordinating the deployment.
4. The change must be as small and targeted as reasonably possible.
5. The team must record the reason, approver, scope, and rollback plan.

If immediate action is necessary to reduce imminent harm and normal recording is temporarily impossible, the incident lead must ensure the missing record is completed as soon as practical after stabilization. This narrow emergency exception is not a general bypass for ordinary releases.

## 5. High-risk changes

Changes affecting authentication, authorization, payment processing, customer data, production databases, or core infrastructure require review by the relevant system owner in addition to the standard review process. The Engineering Lead may require additional checks.

## 6. Evidence of approval

An approval is valid only when it comes from a person authorized for that approval and is recorded in the approved change/release system with enough context to identify the change.

Recon must not infer approval from:
- A passing CI pipeline.
- A merged pull request.
- A message saying “looks good” without an identifiable authorized approver and change context.
- The fact that a previous release was approved.

If Recon cannot access the approval system, it must say that approval is **not verified** and ask the employee to check the record. It must not state that approval was denied or absent unless it has checked an authoritative source.

## 7. Exceptions and questions

Only the CTO or a formally delegated authority may approve a policy exception. The exception must be explicit, scoped, time-limited, and recorded. If the policy is unclear, pause the release and ask the Engineering Lead or CTO.

## 8. Examples

| Situation | Expected decision |
|---|---|
| Tuesday release, review and CI complete, rollback plan ready | May proceed if no other approval requirement applies |
| Friday release, CI passed, no verified on-call approval | Do not deploy yet; obtain and record on-call approval |
| Friday release, verified on-call approval and standard checks complete | May proceed if no other requirement applies |
| Friday production outage requiring emergency fix | Follow emergency process; incident lead approval and on-call coordination required |
| Friday PR merged but approval record cannot be checked | Approval is unverified; check the authoritative record before deployment |
