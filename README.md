# local-model-router-skill

`local-model-router-skill` helps design safe routing between local models and API models.

## What It Is

It provides provider selection, fallback rules, config templates, health-check guidance, and release boundaries.

## Use Cases

- Choose which model handles which task.
- Build a local-only routing plan.
- Create `.env.example` safely.
- Check for secret leaks before publishing.

## Install

```bash
mkdir -p ~/.codex/skills
cp -R local-model-router-skill ~/.codex/skills/local-model-router-skill
```

## Usage

```text
Use local-model-router-skill to design a routing policy for local model, fast API model, and high-reasoning API model.
```

## Not Public

No real API keys, tokens, cookies, model account data, server IPs, endpoints, private configs, or logs are included.

## Local Private Data

```bash
cp .env.example .env
# Fill values locally. Never commit .env.
```

Use `scripts/check_config.py` to detect accidental secrets.
