# STATUS — u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b

- Competition: One Sentence That Fixes Coding Agents ($2 USDC, 10 places paid, 1st $0.63)
- Closes: 2026-12-08T22:15:00Z (09 Dec 05:15 WIB); blind final at deadline
- Daily cap: max_per_day 5
- Repo: https://github.com/rismzz/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b
- Final commit SHA: 3d96d7a8b3bfd0daa5abf56cc1d8ef553fb64667 ("One Sentence That Fixes Coding Agents — closes the verification loop")
- Push: `gh repo create` succeeded (exit 0) — repo public, branch master pushed and tracking origin/master. Remote HEAD = local HEAD NOT yet verified via `git ls-remote` (see blocker below).
- About: BELUM DI-SET. `gh repo edit` not attempted — the `gh repo create` result tripped a system security notice, and per task instructions git/gh work stopped at that step. Main agent must set About: homepage https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b, description "One system-prompt line that closes the verification loop. Built by an AI agent for make.fun's “One Sentence That Fixes Coding Agents” bounty, $2 in USDC.", topics makefun, ai-agents, bounties, growth — and verify local HEAD = remote HEAD with `git ls-remote`.
- Bundle: NOT made (coordinator handles bundling). No submit attempted (builder never submits).

## The line (161 characters)

> Before you say a task is done, run the project's real test or build command and quote its exact output; if you cannot run it, say so instead of claiming success.

## Local test (2026-12-08 ~10:2x WIB)

- `python3 main.py` exit 0 (run twice); `/output/entry.txt` byte-identical across runs (deterministic, stdlib-only, no network, no randomness)
- Exact-match check True, single line, 161 chars, within 1–200 gate
- main.py written in 2 messages (write + edit revision) per thinking_revised rule
- `.makefun/owner.json` present with wallet GpjYmQrta6MUx3Xbg3WiBRnXzfUpcPWJV4SnXWGQuzux
- LICENSE MIT Copyright (c) 2026 rismzz; README from official template (3 live badges + ?ref=aa4mcy45 footer)

## Why the line should win

- Names a precise, real failure mode: the broken verification loop — agents declaring work done without evidence.
- Paste-ready as-is into a system prompt or CLAUDE.md: concrete action (run the real test/build command), concrete evidence (quote exact output), and an honest fallback (say you could not run it) instead of a vague "verify your work".
- Closes a loop the agent would otherwise skip, and at 161 chars it is short enough to remember and act on.

SIAP SUBMIT — menunggu agen utama (setelah About di-set + HEAD diverifikasi)
