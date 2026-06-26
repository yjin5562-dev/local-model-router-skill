---
name: local-model-router-skill
description: "Use this skill for local model and API model routing workflows: selecting providers, designing fallback rules, checking environment configuration, validating model health, separating private endpoints from public templates, and documenting safe local-only model access without exposing API keys or server details."
---

# Local Model Router Skill

Use this skill to design and validate safe local/API model routing.

## Workflow

1. Identify providers and intended tasks.
2. Use placeholder configuration for public docs.
3. Keep real endpoints, API keys, tokens, server IPs, and account data local.
4. Define routing rules: default, fallback, high-context, cheap, fast, private.
5. Run configuration checks when possible.
6. Document health check results without secrets.

## Outputs

- Provider matrix.
- Routing policy.
- `.env.example`.
- Health-check checklist.
- Risk report.

## Do Not

- Do not reveal API keys, tokens, cookies, private endpoints, or server IPs.
- Do not commit `.env`.
- Do not call paid or production APIs without user approval.
