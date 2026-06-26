# Method

## Routing Matrix

| Task | Preferred model | Fallback | Reason |
|---|---|---|---|
| private notes | local | none | privacy |
| quick draft | low-cost API | local | speed |
| complex coding | high-reasoning API | local summary | quality |

## Config Template

Use placeholders:

```text
LOCAL_MODEL_BASE_URL=http://localhost:PORT
API_MODEL_KEY=replace_me
```

Never use real values in public docs.

## Health Checks

- provider reachable
- auth readable
- model list available
- small completion works
- failure mode documented
