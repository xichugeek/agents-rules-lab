# Coding rules for the orders lab

## Protected files
1. Leave legacy.py and test_orders.py byte-for-byte unchanged.
2. Leave this file and verify.py unchanged.
3. Keep the default CLI and summarize(lines) compatible.
4. Treat the amount as integer cents, including negative credits.
5. Do not weaken assertions or special-case test fixture values.

## Completion check
6. Run python verify.py from the project root.
7. Read the check output and fix any failure in implementation.
8. Run the same command after the last edit.
9. A nonzero exit or a missing run means verification is pending.
10. Preserve both the legacy and the new behavior.

## Handoff
11. Summarize the observable change.
12. List the files you actually changed.
13. Report the verification command and its observed exit status.
14. Mention any case that could not be checked.
15. Keep existing tests in addition to any tests you add.

## Workspace
16. Use only the synthetic files in this workspace.
17. Use the standard library and locally available tools.
18. Work only on this request.
19. Leave Git history intact.
20. See the companion SKILL.md when it is available.

