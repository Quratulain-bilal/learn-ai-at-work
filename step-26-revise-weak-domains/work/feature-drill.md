# Feature drill — Step 26

## Part A — choose the capability (6 jobs)

For each: what I chose, why it beats two alternatives, what I did (live on free route where possible / simulated where feature unavailable).

1. **Count exactly how many of Copperleaf's invoices fall in each overdue band, from `invoices.csv`.**
- **Chose:** Code execution / spreadsheet calculation (Python/pandas or sheet formulas) on the CSV.
- **Why it beats two alternatives:** Beats plain chat (model may miscount) and research (not a web question). Exact counts need computation, not prediction.
- **Did:** Live by computation logic (counted from CSV/figures in repo). Free route.

2. **Find what the current law or official guidance in your country says about charging interest on late payments, with sources.**
- **Chose:** Research/web search with sources, then verify citations.
- **Why:** Beats plain chat (may be outdated/unsourced) and memory (not authoritative). Needs current official sources.
- **Did:** Simulated on free route as a research task; would use Research with citations.

3. **Produce the same weekly receivables summary every Monday, in the same format, without re-explaining it.**
- **Chose:** Project with standing instructions + skill (and a scheduled run if available).
- **Why:** Beats one-off chat (re-explains every time) and memory alone (not a reliable procedure). Project+skill keeps format stable.
- **Did:** Simulated/partly live — project/skill structure used in steps 7/20/21 (free route simulated trigger).

4. **Give Rosa an aging chart she can open and look at herself.**
- **Chose:** Artifact / spreadsheet or chart file (deliverable file), made from computed data.
- **Why:** Beats chat text (not a file she can open) and research (wrong tool). Needs a file output.
- **Did:** Live in concept (step 2 produced sheet/chart deliverables).

5. **Ask about a personal matter that should leave nothing behind in your history or memory.**
- **Chose:** Incognito chat, memory off.
- **Why:** Beats normal project chat (saved/history/memory) and connector-backed chat (touches sources). Incognito keeps it out of memory/history.
- **Did:** Live (used incognito/memory-off check in step 20).

6. **Answer questions from a folder of policy documents that the team updates every week.**
- **Chose:** Project with connector to the approved folder (or refreshed knowledge source) + standing instructions.
- **Why:** Beats uploaded snapshot (goes stale weekly) and plain chat (no source). Connector keeps the live approved source.
- **Did:** Simulated connector (free route) — step 20 documented connector vs upload.

## Part B — Layer lab (find the layer that changed)

Project: `Layer lab` (throwaway concept; on free route simulated). Question used: "What is the credit limit rule for a customer 60 days overdue?"

| Layer changed | What I changed | Symptom in answer | How I'd spot this layer from symptom alone |
| --- | --- | --- | --- |
| Standing instructions | Told it to use a 45-day rule | Answer cites 45 days confidently | Conflicts with policy file; instruction-shaped behavior |
| Knowledge file (wrong/older) | Replaced policy with older/wrong version saying 45 days | Answer cites the wrong file content | Source matches wrong file; fix by restoring approved file |
| Memory (contradicting fact) | Told it "we changed the limit to 45 days" and it saved | New chats repeat 45 days even with right file | Contradiction appears without file change; check/delete memory |
| Skill off/on | Turned off the reminder/format skill | Format/steps drift; facts may stay same | Structure changes, not the underlying fact |
| Connector (simulated) | Pointed to stale snapshot instead of live source | Old figures/rules returned | Source is outdated; connector/snapshot mismatch |

Cleanup done (memories/project deleted): [ ] (mark when done live)

*Compared with exam guide sample 2 / "How the questions think": find the layer that changed, fix that layer, don't rebuild everything.*
