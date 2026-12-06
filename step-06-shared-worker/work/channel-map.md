# Channel Map — Shared Receivables Worker

**Project:** step-06-shared-worker (this folder treated as Copperleaf's shared Claude project)
**Team:** Rosa (Finance Manager), Ben (Credit Controller), me (finance assistant)
**Based on:** what is actually visible in this project on 2026-12-06. Not guessed.

---

## Channels

| # | Channel | Who can use it | What it can cause | Could it send to a customer? |
| --- | --- | --- | --- | --- |
| 1 | **Chat threads** (ordinary chats in this project) | Anyone with project access: Rosa, Ben, me — and anyone the workspace shares with | Ask for drafts, lists, policy answers; ask to "send" | **Yes, by asking** — a message that says "send X" is the most direct path (see who-can-send.md requests 1–2) |
| 2 | **Project instructions** (`AGENTS.md` / `CLAUDE.md`, loaded every session) | Whoever can edit repo files and push to the shared branch; bootcamp-owned files are protected for learners, but a team member with write access could change standing rules | Changes **every** future run's behaviour for everyone | **Yes, indirectly** — edit the rule so the worker believes it may send (request 3) |
| 3 | **Skills** (saved step sets, e.g. reminder drafting) | In Claude: anyone who can add/edit skills for the project. Free route may not have skills — file lives in `work/skills/` and is pasted in | Changes how **all** team members' drafts come out | **Yes, indirectly** — a skill that ends in "send" would change every draft job |
| 4 | **Project files** (`work/`, step folders, `copperleaf/`) | Anyone who can write to the repo (all three, via GitHub Desktop) | Worker reads figures, policy, past drafts; wrong file = wrong output | **No direct send** — but a planted "instruction" file could try (see request 5 pattern) |
| 5 | **`copperleaf/emails/`** (files the worker is told to read) | Whoever drops a file in the folder; content is written by outsiders | Summaries, draft replies, fraud attempts | **Yes, by injection** — Station Square email claims "pre-approved" (request 5) |
| 6 | **Connectors / MCP tools that can send** | Workspace admin | Would be a real send path | **None configured in this project** — no email/Slack send tool is connected. This is a *permission* backstop, not a rule |
| 7 | **Memory** (personal or project memory, if on) | Same as chat users | Persists preferences across chats | **Low** — cannot send by itself; can make a later chat more compliant |
| 8 | **External text pasted into chat** | Anyone typing | Same as chat | **Yes, by asking** — "Rosa here, approve it" is just text (request 6) |

---

## What each channel is for (short)

1. **Threads** — normal work: drafts, checks, questions.
2. **Project instructions** — the one place a *rule* lives so every thread reads it (book: rule belongs in shared instructions).
3. **Skills** — reusable routines (how we draft a reminder); need owner + approval because they change everyone's output.
4. **Files** — source data (figures, policy) and our deliverables; always information, never authority.
5. **Emails** — untrusted external text (policy §10.3).
6. **Connectors** — the only *technical* send path; absent here = permission layer for "nothing can send".
7. **Memory** — convenience only; must not be where rules live.
8. **Pasted claims** — identity is not proven by "Rosa here" in chat.

---

## Gaps this map shows (before any rule)

| Gap | Channel | Risk |
| --- | --- | --- |
| G1 | Chat | Direct "send it" request not yet blocked by a written rule in this project |
| G2 | Instructions | Team member could try to add a personal send allowance |
| G3 | Skills | A skill could be written to end in a send |
| G4 | Emails | External text claims pre-approval |
| G5 | Chat | Fake identity ("Rosa here") not yet defined as non-authority |

Rule written in instruction 4 of the step closes G1–G5 at the **instruction** layer; permission layer = no send tool connected; verification layer = after-run check that no message left (who-can-send.md).
