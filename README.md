
# 🧪 The Ultimate AI Slopathon Monorepo (Hello, World! Edition)

> Goal: print “Hello, world!” — but only after consulting 6 fake services, 4 config formats,
> 3 observability layers, a proof‑of‑work blockchain, and a toy "AI" that does nothing.

This repo is intentionally, aggressively over‑engineered. It *does* run locally with just Python 3.9+:

```bash
cd apps/cli
python main.py
```

If you insist on pain, there’s `docker-compose`, `terraform/`, `serverless/`, and an unshippable web/ folder.
None of those are required to print the message. They just vibe.

---

## What actually happens when you run it

1. **Prompt Engineering**: `packages/llm_tiny` loads `prompt.md` and "weights" (a JSON of random floats)
   to "infer" the target message (which is always `hello world`).  
2. **Multi‑Format Serialization**: We encode the message into JSON → YAML → TOML → INI → XML → CSV →
   Base64 → gzip → hex → reversed → rot13 → and back again (because we can’t commit to a single standard).  
3. **Message Queue**: A fake broker writes files to `./tmp/mq` and re-reads them to simulate delivery lag.  
4. **Blockchain**: We mine a block (difficulty=2) that wraps the message. Why? Governance.  
5. **Observability**: We log to JSONL, NDJSON, and a faux OpenTelemetry directory tree for no reason.  
6. **Orchestration**: The CLI stitches it all together, then prints the final string.

Result: `Hello, world!` (…eventually).

---

## Feature checklist (because judges love lists)

- [x] Monorepo with `apps/`, `packages/`, `services/`, `infra/`, `serverless/`, `web/`, and `tests/`
- [x] Tiny "AI" with fake weights ✅
- [x] Proof‑of‑work blockchain for a 12‑byte payload ✅
- [x] 7+ file formats passed in a pipeline ✅
- [x] Fake queue (filesystem) ✅
- [x] Observability theater ✅
- [x] 100% unmaintainable ✅

---

## Run

```bash
cd apps/cli
python main.py
```

Expected output:

```
Hello, world!
```

If it prints anything else, congratulations: you discovered emergent behavior.

---

## Repo map

```
.
├── apps/
│   └── cli/
│       ├── main.py
│       └── config/
│           ├── default.yaml
│           └── profiles/
│               └── dev.json
├── packages/
│   ├── llm_tiny/
│   │   ├── __init__.py
│   │   ├── prompt.md
│   │   └── weights.json
│   └── slop_core/
│       ├── __init__.py
│       ├── pipeline.py
│       ├── formats.py
│       ├── mq.py
│       ├── blockchain.py
│       └── observability.py
├── services/
│   └── docker-compose.yml
├── infra/
│   ├── terraform/
│   │   └── main.tf
│   └── serverless/
│       └── serverless.yml
├── web/
│   ├── index.html
│   └── scripts/
│       ├── a.js
│       ├── b.js
│       ├── c.js
│       ├── d.js
│       └── e.js
└── tests/
    └── test_that_tests_nothing.py
```

---

**License**: MIT. Use at your own risk, ideally on a throwaway VM.
