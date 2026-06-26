# Output Example

| Route | Model | Fallback | Boundary |
|---|---|---|---|
| private-notes | local-private | none | never leave machine |
| draft-copy | api-fast | local-private | no private data |
| code-review | api-reasoning | local-private | scrub secrets first |

Release status: public-safe if only placeholders are committed.
