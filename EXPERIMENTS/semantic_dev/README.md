# Development fixture

**Development only.** Twelve deliberately simple, public-answer tasks (4 formal, 4 causal, 4 Python). These test scoring plumbing, not AGIL superiority. Do not use as held-out evidence.

```mermaid
flowchart LR
 A[Task prompt only] --> B[Solver]
 B --> C[Numeric answer]
 D[Reference key] --> E[Exact rational comparison]
 C --> E
 E --> F[Correct or incorrect]
```

Run `python check.py` for 36 smoke assertions. Run `python check.py answers.json` with a JSON object mapping task IDs to numeric strings. Missing and malformed answers fail. The checker scores final answers only, not reasoning quality. A local equivalent fixture passed all 36 assertions; published files have not been executed in GitHub CI. Reference keys are authored, not independently audited. No model comparison has been run.

Next: define matched prompts, add harder development tasks if needed, verify session isolation and resource accounting. Keep held-out tasks separate.
