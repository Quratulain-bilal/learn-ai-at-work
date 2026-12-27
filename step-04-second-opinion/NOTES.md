# Step 04: A Second Opinion and the Human Check — NOTES

**Route:** Free — ordinary chats on claude.ai + ChatGPT (second opinion)
**Date:** 2026-12-06
**Time spent:** about 4 hours (goal + two rounds + real ChatGPT review + 23-line fact-check + rewrite after review)

---

## Maine is step mein kya kya kiya (detail mein)

### 1. Goal pehle likha (`work/goal.md`)

Step ka pehla instruction tha: draft se pehle goal likho. Maine `goal.md` mein **5 criteria** banaye — har ek ko **1/2/3** grade diya:

- C1: Sab figures figures.csv se aaye hain (koi bhi number apne se nahi)
- C2: Age bands theek hain (Not yet due / 1–30 / 31–60 / 61–90 / Over 90)
- C3: Policy ke claims policy ke sections se match karte hain
- C4: Largest customer exposure sahi hai
- C5: Bank ko clearly samajh aa jaye (headline, tables, sources)

Saath mein **stop rule** likha: jab tak koi bhi criterion **2 se kam** ho, improve karo; jab sab **≥2** ho, **ruk jao** — zyada rounds sirf prose polish karenge, kaam nahi. Aur **non-negotiables**: koi invented figure nahi, koi "approx/about" nahi jab exact number available ho, policy ka meaning change nahi.

Ye isliye important tha kyunki bina goal ke reviewer sirf "acha lag raha hai" bol sakta hai — goal se grade **measurable** banta hai.

### 2. Round 1 draft likha (`work/bank-summary.md`)

Sirf `figures.csv` + policy use karke pehla draft banaya. Structure: headline → age bands table → largest exposure (Harbourline) → policy reminder schedule → sources.

### 3. Reviewer thread mein grade karwaya (`work/rounds.md`)

**Alag thread** (writer nahi, reviewer) mein draft bheja with goal. Reviewer ne har criterion grade kiya with quoted lines.

**Round 1 ka grade: 9/15** (C1=2, C2=2, C3=2, C4=2, C5=1) — breakdown matches `work/rounds.md`

C5 mein kya problem thi:
- Headline page ke middle mein thi, top pe nahi
- "about 28%" likha tha jabke exact 27.7% figures.csv mein tha
- Harbourline ke liye hold **action** nahi tha — sirf "oldest 72 days" likha tha, yeh nahi kiya 60-day threshold cross ho chuka hai aur hold proposal banta hai

**Round 2 mein sirf wahi badla** (reviewer ke kehne par):
- Headline top pe move ki
- Exact percentages (27.7%, 40.8%)
- Harbourline ke liye hold action add ki

**Round 2 grade: 12/15** (C5 1→2, baaki sab ≥2)

**Stop rule trigger hua** — 2 rounds mein sab ≥2 ho gaya, **Round 3 nahi kiya**. Yahi stop rule ka matlab hai.

### 4. ChatGPT se asli second opinion liya (`work/chatgpt-review.md`)

**Pehli baar galti hui:** maine "fresh Claude chat" ka fallback use kar diya tha. User ne sahi pakda — **asli ChatGPT review lena tha**.

**Phir kiya:** User ne files ChatGPT mein attach ki (`goal.md`, `bank-summary.md`, `figures.csv`, policy) aur ye prompt diya:

```text
You are a second reviewer, independent of the AI that wrote and graded this. Read goal.md and bank-summary.md. List anything that is wrong, unclear, missing or not supported by figures.csv or the policy. For each point, quote the line, say what is wrong and how sure you are. Don't rewrite the summary.
```

**ChatGPT ne 5 findings diye:**

| # | Finding | Mera disposition |
|---|---------|------------------|
| 1 | Disputed invoice (1,084.06) ko overdue total se exclude kiya — policy §148 kehti hai "past due date and not fully paid" = overdue hai, sirf §6.2 reminders rokta hai, overdue status nahi. Total past due incl. disputed = 18,849.70 | **ACCEPTED** — bank reader ko clearly batana padega ki 17,765.64 disputed exclude karta hai; 18,849.70 bhi dikhaya |
| 2 | Credit-hold rule incomplete — §4.1 ke **do triggers** hain: (1) koi invoice >60 days, **ya** (2) balance >10% over limit. Sirf pehla likha. Saath mein §4.3 approval chain missing (CC proposes → FM approves → Owner ko same day agar limit >10,000) | **ACCEPTED** — dono triggers + propose→approve chain add ki |
| 3 | Harbourline credit limit 25,000 independently verify nahi hui (customers.csv ChatGPT ko nahi bheji thi) | **CHECKED, NOT A PROBLEM** — maine fact-check F12 mein customers.csv C001 se verify kiya = 25000. Upload miss tha, figure galat nahi |
| 4 | "Places an hold" likha — lagta hai automatic hai, jabki §4.3 mein proposal + approval chahiye. CSV mein hold-approval status nahi, sirf invoice status hai | **ACCEPTED** — "triggers a hold proposal" kar diya + note added ki formal hold FM confirmation maangta hai |
| 5 | Headline mein nahi bataya ki overdue figure disputed exclude karta hai (Finding 1 alag se communication problem) | **ACCEPTED** — headline mein "(excluding the disputed invoice)" add kiya |

**Extra point bhi accept kiya:** §6.2 mein sirf **disputed invoice** ke reminders rukte hain — same account ke **baaki invoices** chalte hain. Ye distinction summary mein nahi tha, ab hai.

**ChatGPT ne arithmetic independently verify kiya:** saari band totals, Harbourline balance, 27.7%, 40.8% — **sab match**. Uska final verdict tha: "I would not approve this summary for the bank yet" — figures strong hain lekin classification aur clarity theek karni hai. **Maine 4 clarity/completeness fixes apply kiye; koi source figure nahi badla.**

### 5. Human fact-check (`work/fact-check.md`) — 15 figures + 8 policy claims

Har figure hand-se trace kiya spreadsheet/calculator se:

- F1–F9: totals aur bands — sab match
- F10–F13: Harbourline 10,211.79, 27.7%, limit 25,000, 40.8% — sab match
- **F14 mein pakda:** draft mein "four overdue invoices" tha — actually **5** hain (INV-4141, 4161, 4193, 4207, **4238** — ye 5 days overdue hai, maine group-by se manually ginna). **Dono AI reviewers ne ye pass kar diya tha.** Fix kiya.
- F15: oldest 72 days — match

Policy claims P1–P8: har ek policy ke exact section se match.

**ChatGPT review ke baad fact-check update:**
- F2/F3 ke paas ab overdue = 17,765.64 (excl. disputed) + total past due incl. disputed = **18,849.70** (17,765.64 + 1,084.06) — dono verified
- P5/P6 expand: do hold triggers + approval chain (§4.1 + §4.3) — ab summary mein hai, fact-check mein bhi confirm

---

## Discussion Questions (Case 1) — mere jawab

**1. Nisha asal mein kya solve kar rahi thi: money, career, ya AI ka dar? Ek book teeno solve kar sakti hai?**

Teeno ek saath, lekin sabse gehra **dar** tha — usay proof chahiye tha ki wo tools ko *manage* kar sakti hai, sirf use nahi. Money aur career uske baad aate hain. Ek book **method + confidence** de sakti hai; clients aur P&L nahi — wo company banane se aate hain.

**2. Claude ne apni work ko 9.5 diya. ChatGPT ne same work ko 8 aur 7. Kaunsa score trust karoge aur kyun?**

Kisi ko bhi **fact** ke roop mein nahi. Neeche wale independent scores thoda zyada weight dunga kyunki unhone work **banaya nahi** (self-kindliness kam hai). Lekin asal jawab: **fact-check trust karo, grade nahi.** Meri run mein human check ne ek wrong count pakda jo dono AI reviewers ne pass kar diya tha.

**3. Nisha ne khud kaunse decisions liye? Sabse bada farak kya pada?**

Goal draft se pehle likhna; alag reviewer rukna; stopping rule; final human check. Sabse bada: **goal pehle likhna** — uske bina "9.5" ka koi matlab nahi, aur rounds galat cheez polish karte hain.

**4. AI tools Nisha se zyada add kar rahe the. Kyun? Usne control kaise rakha?**

Models helpful dikhne ke liye zyada dete hain. Usne control rakha explicit scope se ("only what the review asks"), written goal se, aur stop rule se — mere Round 2 mein "Change only what the review asks" wahi cheez thi.

**5. Nisha ko agla kya karna chahiye: book, method change, ya company?**

Company (ya pehla client) **usi method** ke saath — method hi product hai. Risk: method ko hamesha polish karte rehna instead of ship karna. Evidence: uska method already ek checked, signable deliverable ek shaam mein de chuka hai.

---

## Har reviewer ne kya pakda jo doosron ne nahi pakda

| Reviewer | Kya pakda | Doosron se kyun miss hua |
|----------|-----------|--------------------------|
| **Claude (writer + reviewer rounds)** | Round 1 mein C5 fail: headline buried, "about 28%" jab exact tha | Writer apne text ke bohot kareeb tha; second opinion facts pe focus karta hai, presentation pe nahi |
| **ChatGPT (asli second opinion)** | (a) Disputed invoice ko overdue se exclude karna without saying so; (b) §4.1 ke **do** hold triggers missing; (c) "places on hold" = automatic lag raha hai jabki approval chahiye; (d) §6.2 ka distinction (baaki invoices still chased) | Internal reviewer ne looser paraphrase accept kar liya tha; sirf **bahar ka reader** word-for-word policy se compare karta hai |
| **Main (human fact-check)** | **Harbourline overdue count 5 thi, 4 nahi** — ye figure dono AI ne pass ki thi | Dono AI ne draft ka count trust kiya; sirf figures.csv ko **haath se re-group** karne se INV-4238 (5 days) dikha |

**Lesson:** Second opinion ne *policy ke against wording* pakda; human ne *source ke against arithmetic* pakda. **Kisi AI grade se ye nahi ho sakta tha.**

---

## Memory vs instructions (Step 05 ka lesson, yahan bhi yaad rakha)

Jab maine step-05 mein fresh chat se poocha "Copperleaf ka reminder schedule bina file padhe batao" — usay **pata nahi tha**. Rules yaad (memory) se nahi, **files se** aate hain jo har run padhta hai. Isi tarah yahan: policy ka exact text (`credit-and-collections-policy.md`) hi source hai, yaad ya kisi AI ka "general knowledge" nahi.

---

## Reflection

**Jo seekha:**
Grade **opinion** hai, fact-check **measurement** hai. Alag writer/reviewer threads ne Round 1 ko honest rakha (reviewer ko writer ki optimism nahi dikhi). ChatGPT ka best catch tha **policy wording ke against** — §4.1 ke do triggers, §4.3 approval chain — jo internal reviewer ne smooth over kar diya tha. Aur human check phir bhi sabse zyada matter karta hai: usne ek wrong count pakda jo **dono AI ne approve** kar diya tha.

**Jo mushkil tha aur kaise paar kiya:**
ChatGPT review ke baad **temptation** thi sab kuch dobara likhne ki — lekin sirf 4 clarity fixes kiye, **koi figure nahi badla**. Stop rule ne Round 3 rokha; ChatGPT review ne "rewrite" nahi karne diya (usne khud kaha "I have not rewritten the summary").

**Jo agla seekhunga (apne aap):**
Kaise aisa grading guide likhun ki do independent reviewers **1 point ke andar** score karein — abhi C5 ("bank-ready") subjective hai, jahan mere reviewers sabse zyada disagree karte hain.
