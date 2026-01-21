---
id: 6
title: Fixed RuntimeWarning with __main__.py Entry Point
stage: misc
date: 2026-01-21
surface: agent
model: Claude Haiku 4.5
feature: todo-app
branch: main
user: project-initiator
command: /sp.hotfix
labels: ["hotfix", "ux-improvement", "documentation"]
links:
  spec: specs/v1/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - src/__main__.py
  - README.md
  - CLAUDE.md
tests: []
---

## Prompt

User reported RuntimeWarning when running todo commands:
```
<frozen runpy>:128: RuntimeWarning: 'src.cli.main' found in sys.modules 
after import of package 'src.cli', but prior to execution of 'src.cli.main'
```

Request: Add __main__.py entry point to eliminate this warning and provide cleaner command syntax.

## Response snapshot

Issue Fixed:
- Created `src/__main__.py` as entry point
- Allows command: `python -m src <command>` instead of `python -m src.cli.main <command>`
- Eliminates RuntimeWarning about module reloading
- Cleaner, more intuitive CLI syntax
- Updated all documentation (README.md, CLAUDE.md) with new command format
- Verified functionality with integration tests

**Before**: `python -m src.cli.main add "Buy milk"` (with warning)
**After**: `python -m src add "Buy milk"` (clean, no warning)

## Outcome

- ✅ Impact: User experience improved; cleaner command syntax; no more warnings
- 🧪 Tests: Integration tests pass; all 5 commands functional
- 📁 Files: src/__main__.py created; README.md and CLAUDE.md updated
- 🔁 Next prompts: None - hotfix complete
- 🧠 Reflection: Proper Python package entry point eliminates runtime issues; best practice for distributable applications

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): null
- Next experiment: None - feature complete

