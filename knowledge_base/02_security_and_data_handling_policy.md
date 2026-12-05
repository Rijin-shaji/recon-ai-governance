# Northwind — Security and Data Handling Policy

**Document type:** Fictional company policy  
**Version:** 1.0  
**Status:** Sample data for the Recon assessment  
**Owner:** Security Owner  
**Approver:** CTO  
**Last reviewed:** 2 December 2026

## 1. Purpose

This policy sets basic expectations for protecting Northwind systems, credentials, and customer information. It applies to employees, contractors, and anyone handling Northwind information.

## 2. Information categories

For this sample policy, information is classified as:

- **Public:** Approved for public release.
- **Internal:** Ordinary non-public business information.
- **Confidential:** Sensitive business, operational, or customer information.
- **Restricted:** Credentials, authentication secrets, private keys, security tokens, and highly sensitive customer information.

When unsure, treat information as Confidential and ask the Security Owner.

## 3. Credentials and secrets

- Never place passwords, API keys, access tokens, private keys, or recovery codes in source code, public repositories, issue descriptions, or ordinary AI prompts.
- Store secrets only in the company-approved secrets manager.
- Do not share individual credentials with colleagues.
- Rotate a secret promptly if it may have been exposed and notify the Security Owner.
- Use least-privilege access and remove access when it is no longer required.

## 4. Customer and production data

- Access customer data only when required for an authorized work task.
- Use synthetic or anonymized data for development and demonstrations whenever possible.
- Do not copy production customer data to personal devices or unapproved services.
- Do not expose customer personal information in AI prompts unless the specific AI service and use case have been explicitly approved.
- Follow applicable customer commitments and internal retention requirements.

## 5. Use of AI assistants

Before submitting information to an AI assistant, employees must consider the information classification and whether that assistant is approved for the data.

Unless explicit approval exists, do not submit:
- Restricted information.
- Production credentials or secrets.
- Customer personal data.
- Confidential incident details that could expose customers or systems.

AI-generated code or advice must be reviewed and tested before use. AI output is not a security approval.

## 6. Security incidents

Suspected credential exposure, unauthorized access, data leakage, or malware must be reported promptly to the Security Owner and the on-call engineer. Do not attempt to conceal or quietly work around a suspected incident.

## 7. Recon behaviour

Recon should flag obvious requests to reveal, paste, or commit secrets and should remind employees to use approved secure channels. Recon must not request that an employee paste a secret into the chat to verify it. Recon cannot determine whether a service is approved unless it has access to a current authoritative approved-tools list.
