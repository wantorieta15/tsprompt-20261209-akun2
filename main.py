"""One-Shot TypeScript Prompt Formula.

Writes a reusable, paste-ready prompt formula to entry.txt: role, concrete
engineering constraints, a verification loop with proof, and placeholders so
the same formula adapts to any TypeScript project.
"""

import os

ENTRY = """SHIP-IT — one-shot TypeScript prompt. Paste as-is, fill [BRACKETS]:

You are a senior TypeScript engineer building [APP]: [ONE-LINE GOAL]. Stack: [STACK, e.g. Node 22 + strict TS 5.6]. First list every file + exports, then deliver [FEATURES, 3-7 bullets] in one pass.

NON-NEGOTIABLES: strict mode on; no `any`, `as`, `!`, `@ts-ignore` — type every boundary (API, env, DB) with zod-style schemas; every error path returns a typed Result or throws a named Error, never fails silently; no TODOs, no stubs, no dead code.

PROOF BEFORE "DONE": (1) `npm run build` clean, (2) `npm run lint` zero warnings, (3) tests cover the happy path + 2 edge cases per feature and pass. Paste full build/lint/test output; if any gate fails, fix and re-run — never ship red.

EXAMPLE: [APP]=expense tracker, [STACK]=Node 22 + strict TS 5.6 + SQLite, [FEATURES]=`POST /expenses`, `GET /expenses?month=2026-12`, `GET /summary?month=`, each tested.

ADAPT: swap [STACK]/[FEATURES] per project; keep the gates identical."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
