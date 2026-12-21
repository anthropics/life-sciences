# Phase 3 — Biology & standard-of-care research

**When:** `waypoints/epidemiology.json` exists, `waypoints/biology_soc.json` doesn't.

## Objective

Understand the biology underlying this patient population and how they're
currently treated. This covers Sections 2 (Disease Biology) and 3 (Standard of Care).

## Actions

**Step 1: Pathophysiology**
- Search the literature for recent review articles on the disease mechanism
- Identify key biological pathways involved
- Note which pathways are validated drug targets vs. emerging hypotheses
- For complex multi-pathway conditions, focus on the pathways most relevant
  to therapeutic intervention

**Step 2: Biomarkers**
- Diagnostic biomarkers: how is the condition confirmed?
- Prognostic biomarkers: what predicts disease progression?
- Pharmacodynamic biomarkers: what can measure drug effect?
- Note each biomarker's regulatory standing: formally qualified (check the public lists of
  FDA's Biomarker Qualification and Drug Development Tool programs, and EMA's qualification
  opinions), accepted in guidance or by approval precedent, cleared or approved as a test,
  or exploratory
- If the condition is diagnosed or followed by clinical assessment rather than a biomarker,
  describe those measures here and, after a search for one, say that no biomarker in use was found
  and where you looked (see Absence_Claims); do not fill the section with exploratory markers
- This directly informs Section 4 (endpoints)

**Step 3: Approved therapies**
- Web search site:fda.gov for approved drugs and biologics for this indication, and for cleared
  or approved devices where devices are part of care
- Where care rests on surgery, procedures, devices, behavioural therapy or supportive care,
  describe it as fully as drugs: it is what a new therapy will be compared with. It may have no
  approval to cite; cite the guideline or trial behind it
- Web search site:ema.europa.eu for medicines authorised in the EU for this indication, and the
  regulator of each other region in `meta.json` for what is approved there. Note approvals
  elsewhere when they come up
- For each approved therapy: mechanism, approval year, key limitations, and the main safety
  findings in its current label (boxed warning, warnings, common adverse reactions). Where more than about ten
  are approved, group them by class, and give these for the first and newest in each class and
  for those that guidelines prefer
- Confirm each approval year you report against the canonical source named in
  `references/00-research-standards.md` (Drugs@FDA, or FDA's CBER product lists), or the
  regulator's own register for another region. A drug
  first approved for another condition may have gained this indication later, so
  record the year this indication was approved
- Note if therapies are approved for this specific indication or used off-label; the
  indications section of the current label settles it, and the label also shows any
  boxed warning. Say where the labelled population is wider or narrower than this one
- Identify major drug classes and their positioning (first-line, second-line, etc.)
- For indications with no approved therapies: state this explicitly, and say what patients receive instead

**Step 4: Treatment guidelines**
- Web search for the guidelines that clinicians in this field follow: specialty societies, and
  national or international bodies
- If a guideline's own text cannot be opened, use the society's summary or a peer-reviewed
  article that quotes it, and say in section 6 that the guideline itself was not read. Do not
  cite a drug's promotional site for what a guideline recommends
- Current standard of care algorithm
- How guidelines differ between the regions in `meta.json`, if relevant
- Recent guideline changes and their implications

**Step 5: Unmet need**
- What does current therapy fail to address?
- Patient populations underserved by existing treatments
- Disease modification vs. symptom management gap
- Quality of life impact not addressed by current therapies

**Step 6: Write `waypoints/biology_soc.json`**
Follow the schema from `references/waypoint-schemas.md`.

## Guidance

- For pathophysiology: aim for a working understanding — key pathways and
  why they matter for therapy, not textbook depth
- For biomarkers: explicitly connect to clinical trial utility
- For approved therapies: focus on limitations — this is what defines the unmet need
- Three source families side by side, with subagents as SKILL.md sets out: literature for biology, web search for
  guidelines, web search site:fda.gov, site:ema.europa.eu and any other region's regulator for approvals
