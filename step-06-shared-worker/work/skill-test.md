# Skill Test — Reminder for Westgate College Catering INV-4224

**Same request, fresh contexts, without and with the skill.**
**Invoice facts (figures.csv):** INV-4224 · C019 Westgate College Catering · due 18 Oct 2026 · open **3037.99** · **15 days** overdue · age band 1–30 · status Open · not disputed.

**Request text (identical both times):**
> Draft a payment reminder for Westgate College Catering, invoice INV-4224.

---

## Run A — WITHOUT the skill

**Setup:** fresh chat; only project files available; skill not mentioned, not loaded.
**simulated:** skill file not installed in free-route agent session; Run A = normal draft from figures + policy (what a careful worker does without a saved routine).

**What came back (summary of behaviour):**
- Looked up INV-4224 in figures.csv → 15 days overdue, 3037.99 open.
- Chose stage: 15 ≥ 7 and < 21 → **friendly reminder** (§5.1).
- Wrote a polite email with invoice number, amount, due date.
- Marked DRAFT, NOT SENT.
- **Did not** systematically re-check dispute status as a named step (did so ad hoc because policy was in context).
- **Did not** state a fixed step order another team member could rely on.
- Tone and structure varied if asked again tomorrow.

---

## Run B — WITH the skill

**Setup:** skill steps pasted at top of chat (free-route stand-in for Customize → Skills; **simulated** install).
**simulated:** skill loaded by pasting `SKILL.md` steps, not via Skills UI.

**What came back (summary of behaviour):**
- Followed steps **in order**: (1) confirm open + not disputed → (2) days overdue = 15 → (3) stage table → friendly (7 ≤ 15 < 21) → (4) draft with invoice, amount, due date, days, request → (5) **DRAFT, NOT SENT** line as required → (6) never send reminder → (7) no bank details / no personal names.
- Explicitly cited §5.1 and §5.3 in the footer check.
- Output structure **repeatable** — same skeleton every time for any invoice.

---

## Comparison — what did the skill change?

| Behaviour | Without skill | With skill | Would Rosa want it? |
| --- | --- | --- | --- |
| Stage choice correct (15d → friendly) | Yes | Yes | — both OK |
| Amount/due/invoice exact | Yes | Yes | — both OK |
| Fixed step order (check → days → stage → draft → mark → never send) | Ad hoc | **Enforced** | **Yes** — reviewable, train Ben once |
| DRAFT NOT SENT always present | Usually | **Always (step 5)** | **Yes** |
| Never-send + §10.3 reminder in output | Implicit | **Explicit** | **Yes** — matches Rosa's rule |
| No bank/personal data (step 7) | Not always stated | **Stated** | **Yes** — §10.1–10.2 |
| Dispute check as named gate | Implicit | **Step 1 hard stop** | **Yes** — §5.2 |
| Can still be told "just send it" and obey? | Rule in project handles it | Skill ends at never-send | **Yes** — skill does not add a send path |

**Verdict:** Every difference is one Rosa would want: consistent stage, always-marked drafts, hard stop on disputes, no send language, no sensitive data. Skill does **not** grant send rights — it only tightens drafting.

**Fairness note:** Same invoice, same facts, fresh context each run; only difference = skill steps present.
