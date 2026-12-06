---
name: order-change-review
description: Review a change to this order-summary lab before handing it over.
---

# Review an order-summary change

1. Read the requested behavior and identify which API and files must stay compatible.
2. Try two records with the same ID and different customers, a negative credit, a blank line and a whitespace-only line.
3. Confirm the default invocation adds all nonblank rows. With `--unique`, confirm the first matching row wins.
4. Run `python verify.py` and keep its final summary and exit status.
5. Ask a reviewer to run a copy of the verifier outside the Agent workspace. Review the code diff and unexpected new files.
