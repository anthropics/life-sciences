# Phase 5 — Synthesis

**When:** `waypoints/regulatory_trials.json` exists.

## Objective

Read all waypoint files and write the final Markdown report.
Also write `research_output.json` for downstream consumers.

## Output structure

**Final Output**: `waypoints/indication_dossier_report.md`

```markdown
# Indication Dossier: [Name]

**Definition**: [one-sentence clinical definition]
**Codes**: [ICD-10-CM and ICD-11 codes, and the field's own classification where it has one, each linked to its source. Say so if no code is specific to this population, or write "Not a standard diagnostic entity"]
**Parent Indication**: [parent name, or "None"]
**Prepared**: [date], from sources available on that date. [One line, in the reader's terms, on what could not be done, such as "registry totals could not be counted" or "most journal full texts could not be opened". Tool names go in section 6.]

## Summary
[Three or four short paragraphs, about 250 words in all, with no labels: who the patients are
and how many; how they are treated today and what regulators accept; what has worked, what
has failed and why; and, in a last sentence or two, the main limits of this dossier. Every
figure and date here is covered by a link and also appears in the body. If the request names a focus, answer
it here.]

## Focus: [what the user asked about]
[Only when `additional_context` names a question or area to focus on. Put the evidence on it
here, in one place. For each question: one table that sets it side by side (for a question about
endpoints, one row per trial with its phase, the instrument, the result on each endpoint and
whether that was the primary one), then up to four
paragraphs on what it shows, what regulators have said about it, for and against, and what follows
for a new trial. Later sections point here instead of repeating it. The rules for sections 1-5
hold here too.]

## 1. Population Definition & Epidemiology

### 1.1 Diagnostic Criteria
[How this population is identified. Consensus definitions, diagnostic criteria.
Note if criteria are evolving or non-standard.]

### 1.2 Prevalence & Incidence
[How many patients, worldwide and by region. Trends. How good the data are.]

### 1.3 Demographics & Risk Factors
[Age, sex, racial/ethnic distribution. Key risk factors and comorbidities.]

### 1.4 Natural History
[Disease course, progression, staging. Mortality data. Key inflection points.]

## 2. Disease Biology

### 2.1 Pathophysiology
[Key biological pathways. Validated vs. emerging therapeutic targets.]

### 2.2 Biomarkers
[Diagnostic, prognostic, pharmacodynamic, each with its regulatory standing and its use in
trials. Or: the clinical measures used instead, and "No biomarker in use was found in [what was
searched] as of [date of the newest source checked]."]

## 3. Standard of Care

### 3.1 Approved Therapies
[Approved drugs, biologics and devices by region (each one in `meta.json`; others where found) with mechanism,
date this indication was approved, pathway (full, accelerated or conditional) and current
status, limitations, and the main safety findings in the label. Procedures and non-drug therapies that are part of usual care belong
here too.
Or: "No therapy was found to be approved for this indication in [regions checked] as of
[date of the newest source checked]", followed by what patients receive instead.]

### 3.2 Treatment Guidelines
[Current SOC algorithm. Specialty society recommendations.]

### 3.3 Unmet Need
[What current therapy fails to address. Disease modification gap.
Underserved populations.]

## 4. Clinical Endpoints & Regulatory Path

### 4.1 Accepted Endpoints
[Primary endpoints accepted by the regulator of each region covered. Surrogate vs. clinical.
Or: "No guidance specific to this indication was found from [regulators checked] as of
[date of the newest source checked]."]

### 4.2 Regulatory Precedents
[Key approvals, guidance documents, advisory committee discussions.]

### 4.3 Trial Design Parameters
[Typical trial sizes, durations, comparators, control-arm rates.
Based on the pivotal trials found in the registry.
If the list of trials runs past about ten rows, put it in "Appendix: Trials found" and keep
here the patterns, each with the trials that show it.
Per-patient cost only where a cited source states one.
Or: "No published per-patient cost was found."]

## 5. Key Trials

### 5.1 Landmark Trials
[The trials that shaped current practice, usually 3-7. One short paragraph each, opening with
the trial's name in bold and its registry ID where it has one: intervention, sponsor, design,
the population analysed and its size, the primary result against its comparator, and then, in
a full sentence, what changed because of it (an approval, a guideline, the design of later
trials). If nothing changed, leave that sentence out. When several trials report the same
endpoints, put those figures in one table instead. Give every result in the same order,
treatment then control.]

### 5.2 Notable Failures
[A table of the significant failures: intervention and mechanism, trial, result, including any
stopped for safety. Then one to
three paragraphs on why they failed and what that means for a new trial. Give an explanation
where the investigators, a regulator or a review gives one, and cite it. Where the explanation
is this dossier's own, say so; where none is known, say that.]

## 6. Limits of This Dossier
[What a reader must know before relying on it, in about 600 words or fewer, not counting the
"Not read in full at source" list. Open with the three to five limits that matter most. Then carry
over the entries in the waypoints' `gaps` and `anomaly_flags`, and the caveats subagents
returned, that bear on a figure, date, status or recommendation the report states; merge
entries that say the same thing. Group them:
- Not found: what was looked for, where, and not found.
- Not read in full at source: one line per source, or family of sources, read only as a search excerpt,
  an abstract, a secondary summary, or a copy hosted by someone other than the publisher or
  agency, with what was taken from it and the sections it feeds. Put first those behind an
  approval status, a guideline recommendation, a landmark result or a figure in the Summary. A
  source whose `read` is `partial` belongs here only if the unread part could change what is said.
- Conflicts: where sources disagreed by enough to change a reader's number or decision, which
  was used and why. A rounding difference, or a few days between an agency's date and a
  company's, stays in the waypoints.
- Currency: the date of the newest source checked for approvals, by region, and for trial
  results; plus any statement whose newest source is more than a year old or shows no date. Use
  `source_date`, not the date a source was accessed.
- Not followed up: therapies, trials or documents that came up but were not researched, or were
  looked at and left out as marginal for this reader, by
  class with a count and one or two examples; the full list stays in the waypoints.
- Tools: connectors that were missing and what that cost.
Leave out housekeeping such as "no injected instructions seen".]

## Appendix: Trials found

[Only when section 4.3 sends the list here. The trials whose registry records were opened, not all
that were found. One row per trial: registry ID as the link, trial
name and intervention, sponsor, population, size, primary endpoint, status. Above it, one line
on how the list was made (query and date), how many trials were found, whether that is a
count or a sample, and how many are listed.]

## Appendix: Sources

[Numbered list of every source used, grouped under bold subheadings by
source type. Numbering is continuous across groups. Title is the hyperlink;
accessed date closes the entry. Add "(excerpt only)" to a source that was cited from a
search excerpt and not opened, "(abstract only)" to a paper read only as its abstract,
"(read in part)" to one whose `read` is `partial`, and "(copy at [host])" to one read somewhere other than
the publisher's or agency's site.]
```

## Actions

**Step 1: Load all waypoint data**
- Read `waypoints/meta.json`
- Read `waypoints/epidemiology.json`
- Read `waypoints/biology_soc.json`
- Read `waypoints/regulatory_trials.json`
- Read `waypoints/sources_evaluated.json`
- If writing reveals a missing value for a field already in a waypoint, one targeted look-up (a
  search and the page it finds) to fill it is fine. Fill the field and add a full source entry
  with its `quote` to that subsection's `sources` (in `meta.json`, to its one `sources` list).
  Correct the `coverage` and any `gaps` or `anomaly_flags` entry that said it was missing, and
  record the source in `sources_evaluated.json`. Do not open new research threads.
- If `additional_context` names a focus that no waypoint's `focus` subsection covers, research it
  first, with subagents as in Phases 2-4, and add it to the waypoint it fits best

**Step 2: Write `waypoints/indication_dossier_report.md`**

CRITICAL: Write to `<workdir>/waypoints/indication_dossier_report.md` (inside waypoints/).

Follow the output_structure above. Key guidance:

*Sections 1-3*: Narrative prose with inline citations. Be specific with numbers
(prevalence rates, trial sizes, approval years). Coverage status belongs in
`research_output.json`, not the prose. In the report, only name what is
partial or missing; never label a section as covered.

*Section 4*: Paragraphs, with a table for the endpoints each regulator accepts and one for trial
parameters where they help. Say in a sentence what exists (guidance, approval precedents,
qualified tools); don't print the waypoint's `regulatory_maturity` value as a label.

*Throughout*: Frame from the patient population perspective. Use the framing
guidance from SKILL.md.

*Figures*: Only generate a chart when it shows a relationship or
distribution that prose cannot. Give each a one-line caption that names the
data source. After rendering, open the image and answer:
does this tell the reader something the surrounding prose does not? Are
title, axes with units, and legend all present and legible? Do axis ticks
and chart type match the data (no fractional ticks on years, counts, or
categories; no misleading scales)? If any answer is no, or you cannot look at
the image, delete the figure rather than regenerating; a table can carry the
numbers.

**Step 3: Edit the report**

Do this as a separate step, with tools, not from memory. Open the report file and read it
through, and search it for lines that start with `- `, `* `, a number and a full stop, or
`**`. Then, in the Summary, the Focus section and sections 1-5:
- Rewrite every list as a paragraph or a table, and remove every opening label. The only lines
  left starting with `**` open with a trial's or drug's name. Search again to confirm.
- Where a paragraph opens with a short sentence that has no figure, name or link, join it to
  the fact that follows or delete it. Do the same for a last sentence that only restates or
  sums up.
- Give a result, date or status in full once in the body, and point to that section elsewhere.
- Check each sentence that has no link. Keep it only if the facts cited beside it support it;
  if it relies on another fact (a trial's design, population or earlier result, what a second
  regulator accepts), find that fact in the waypoints and link it, or cut the sentence.
- Test each statement that something was not found, in the report and in `gaps`. Unless `gaps`
  records a search aimed at that very thing, run one now: for a trial's results, its name, the
  drug's name and code, and any earlier sponsor, with "results" and the main congress. This is not
  a new research thread. If it turns up, use it, with its source, and correct the waypoint; if not,
  add the search to `gaps`.
- Check that the words around each figure give the population, arm and timepoint that its `quote`
  gives, that a condition or criticism its source attaches is kept, and that each comparison or
  cause is one a source states or is worded as yours.
- Check that the nearest link before each figure, in the same sentence or table row, goes to a
  source that states it. If not, give the figure its own link or split the sentence.
- Last, count the words from the Summary to the end of section 6 with a tool, tables included, link
  addresses and the "Not read in full at source" list left out. The aim is 5,000. Above 5,500, cut
  until there are fewer, in this order: facts given twice; facts outside the user's focus that
  don't help this reader size the population, choose an endpoint or design a trial; detail in
  section 6; marginal trials and studies. Cut whole facts, not words out of sentences.

**Step 4: Write `waypoints/research_output.json`**

This file is an index for downstream use. Do not copy the waypoints' contents into it.
```json
{
  "indication_name": "...",
  "parent_indication": "...",
  "prepared": "YYYY-MM-DD",
  "report": "indication_dossier_report.md",
  "waypoints": ["meta.json", "epidemiology.json", "biology_soc.json", "regulatory_trials.json", "sources_evaluated.json"],
  "coverage_summary": {
    "epidemiology": {"covered": [...], "partial": [...], "missing": [...]},
    "biology_soc": {"covered": [...], "partial": [...], "missing": [...]},
    "regulatory_trials": {"covered": [...], "partial": [...], "missing": [...]}
  }
}
```

**Step 5: Mark complete**

CRITICAL: Write `waypoints/indication_dossier_report.md` FIRST, then this step.

The dossier is finished only when every quantitative claim, date and trial
result in the report is cited as `references/06-writing-style.md` requires
and matches the `quote` recorded in the waypoints for the source it links to
(a registry count must instead equal a value in `raw_counts`, or follow from them by the
subtraction in Registry_Search; a date may match `source_date` instead; a value whose `read` is `figure` must be described as read from
a plot),
and every therapy, trial, approval, guidance document and guideline named in a
waypoint either appears in the report or falls under an entry in "Not followed up" in
section 6. Check all three before marking it complete. Correct or remove any
figure that its source's `quote` does not state, or any count that `raw_counts` does not support.

Write `waypoints/progress.json`:
```json
{
  "complete": true,
  "identity_settled": true,
  "output_file": "indication_dossier_report.md",
  "redo": [],
  "current_phase": "synthesis"
}
```

## Guidance

- Follow `references/06-writing-style.md` for form and source attribution
- Length: keep the body (before the appendix) to about 5,000 words, tables included. Get there by leaving out
  restatement, background the reader already knows and marginal findings, never by clipping
  sentences into fragments
- Select. The waypoints hold what was found; the report holds what this reader would use to size
  the population, choose an endpoint or design a trial. That a connector returned something is
  not a reason to report it, and a topic outside the template comes in only if the request asks
- A section is as long as the evidence for it. Where no biomarker, approved therapy or
  guidance was found, or few trials, say so in a sentence or two and move on: a short section
  is correct, not a gap to fill with background
- Be explicit about gaps and data quality limitations
