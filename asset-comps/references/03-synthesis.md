# Phase 3 — Synthesis

## When

`current_phase == "synthesis"`.

## Objective

Transform research findings into a well-organized competitive map. The
output opens with what the landscape means for the subject asset and sets the
main rivals against it. The rest is a reference document, dense with facts
and written to be read through.

## Output format

**Headed sections of prose and tables**

Write the map as paragraphs under headings, with tables for figures that are read side by side. A paragraph
can say why one fact matters for the next. A stack of bullets can't.

- Paragraphs carry the analysis: the bottom line, the section about the subject asset, the standard of care,
  each Level 1 or 2 competitor (apart from minor standard-of-care drugs), and competitive dynamics. These
  sections hold no lists. Where several points belong together, write them as sentences and say how they
  connect.
- Tables carry comparisons across drugs: stage, efficacy, safety, dosing, timing.
- Cite in tables as in prose: each figure in a cell carries its own source link.
- Bullets appear in three places only: the "Other programs" lists, Gaps and Sources. Keep each one to one
  or two sentences, and don't nest them.
- Don't split one drug's description into labelled parts ("Efficacy:", "Safety:", "Limitations:"), whether
  as bullets or as one-line paragraphs.
- Check this after writing, as step 4 under Outputs says.

```markdown
# [Asset Name] ([Company]): [Stage] [Mechanism] for [Indication]

**As of**: [`researched_on` from findings.json]. A research aid built from the cited sources. It isn't investment, medical or regulatory advice. [If the indication was assumed and not given, say so here.]

## Bottom line
[One or two short paragraphs, about 150 words in all, each statement resting on evidence given further down:
where the subject asset sits in the landscape; the two or three most direct threats and why;
who reaches the market first, and when; which patients remain open; what would change this picture.
This is a reading of the evidence. It isn't a recommendation to invest, license or prescribe.]

## About [Asset Name]
[One or two short paragraphs, about 150 words in all, from `mechanism` and `platform` under `subject_asset` in
findings.json: what the drug is, how it works and why its target matters in this disease. If it is built on a
platform, name it and the two to four drugs on it that say most about this one, each with its company,
indication and stage. Say what their record means for this one, and that they are a selection if there are more.
If it isn't platform-based, don't say so: say instead what the record of any earlier drugs with the same target or
mechanism, as given in findings.json, means for it. If findings.json was written before these fields existed,
research them first if the budget allows, and add them to it. If either still isn't known, say so in Gaps; don't
fill it in from memory. For its trial figures, follow "Where the figures go" below; any that belong here come on
top of the 150 words. Source links inline.]

## Main rivals against [Asset Name]
[One table. A row for the subject asset, from `subject_asset` in findings.json, then one for each Level 1
competitor: approved drugs first, then the rest by stage, latest first. If the usual first-line treatment
is at Level 2, and so not in this table, add one row for it straight after the subject asset's row, labelled
"Usual first treatment", with figures from findings.json. Use one row even if there are several options,
and name the others in it. It stays at Level 2, and other Level 2 drugs stay out of the table. Two groups
of Level 1 programs get one row each instead of their own, placed by the latest stage in the group:
same-target programs that haven't reached Phase 2, and programs confined to one country outside the US and
EU, under review or in trials there only, and approved nowhere for the indication. A program under FDA or
EMA review, or in trials in the US or EU, keeps its own row and paragraph. A group's row names every
program in it with its company and stage; their cited figures go in the Pipeline table.
Columns: stage in the indication (with region) and next milestone; efficacy on the endpoint
that matters, with trial and population; safety; dosing and route; timing against the subject asset:
ahead of, level with or behind it in development, on stage and stated milestones. Take the last column
from `timeline` in findings.json. It places drugs by development timing only, never by efficacy or
safety: follow "Comparing across trials" below. Write "Not publicly available" in a cell only where
findings.json does.]

## Standard of Care Context
[One or two paragraphs: what does current SOC achieve? What % reach treatment goals? Key unmet needs?]

## [Category 1 - e.g., "First-Line Therapies" or "EGFR-mutant"]
[One or two sentences on what this category means for the subject asset. With three or more Level 2 drugs
that get a paragraph, then a table of those: drug, class and company; stage; key figure, with trial and
population; what sets it apart. Source links in the cells.]

### [Drug Name] (Generic), [Drug Class], [Company]
[Levels 1 and 2, one paragraph each, apart from minor standard-of-care drugs and the two groups that share a
row in the Main rivals table, which get one paragraph per group naming every program with its company and
stage: Mechanism sentence. Key efficacy and safety, following "Where the figures go" below. Major
limitations. Last, how it compares with the subject asset. Source links inline.]

### Other [Category 1] programs
- [Minor standard-of-care drugs, as defined below, and any marketed drug at Level 3 or 4. One bullet each, one
  or two sentences: Drug Name (Company), mechanism, and the one point that matters. Source links inline.
  Level 3 and 4 programs still in development go in the Pipeline table instead. Leave this heading out if
  there are none.]

## [Category 2]
[Same shape]

## Adjacent Mechanisms
[Different targets competing for same patients. Same shape as the categories above.]

## Pipeline
[One table, latest stage first. Columns: drug and company; mechanism; stage; key data; timeline. A program
described above gets a row with its name and stage only, unless it is in a group row of the Main rivals
table: then its row carries its cited figures. Source links in the cells.]

## Withdrawn/Failed
[One table. Columns: drug and company; what happened and why; lesson for the subject asset. Source links in
the cells.]

## Competitive Dynamics
[A short paragraph on each of these three.]

**Temporal projection**: What will the landscape look like at subject asset's likely launch?

**Combination threats**: Multi-target approaches that could change competitive calculus

**Emerging threats**: Novel modalities or approaches

## Gaps
[What couldn't be found, verified or searched, and the anomaly flags that affect the reader: facts, sources and
competitors. Notes about the run itself (which tools or connectors were available, whether it was
unattended, what was or wasn't downloaded) go in `iteration_notes` in progress.json. Mention one here
only in two cases. Where it limits a stated fact, add a clause beside that fact. Where it limits how
completely competitors were searched, say which registries, regions or kinds of source weren't covered and
what the list may therefore miss. One flat list, with like gaps grouped into one bullet.]

## Sources
[Numbered sources: reference-list citations and licensed records only. Don't repeat sources already linked
inline. Leave the section out if there are none.]
```

## Organizational frameworks

Choose the framework based on how the disease is treated:

**By Line of Therapy** (chronic diseases with escalation: gout, RA):

- Organize: 1L → 2L → 3L → Pipeline
- Shows treatment ladder and where subject asset fits

**By Patient Segment** (oncology with biomarkers):

- Organize: EGFR-mutant, ALK-positive, KRAS G12C, etc.
- Competition occurs within segments

**By Mechanism Class** (rare disease, multiple approaches):

- Organize: Small molecule, mAb, gene therapy, etc.
- Compare approaches to same endpoint

Apply `references/04-writing-style.md`.

**Length**: as a guide, keep the map under about 3,500 words, not counting Sources. Don't drop a competitor
or a cited figure to get there. Save words by not repeating in a paragraph what a table already shows, by
keeping Level 3 and 4 programs and minor standard-of-care drugs to their one bullet or row, and by leaving out
background the reader already knows. In the section about the subject asset, that means general background on
the disease, not how this drug works or why its target matters.

## Content requirements

**For each marketed competitor at Level 1 or 2** (one paragraph of 3-6 sentences):

1. Mechanism (1 sentence)
2. Efficacy with SPECIFIC NUMBERS (see "Where the figures go")
3. Safety with INCIDENCE RATES (see "Where the figures go")
4. Limitations (who can't use it, where it falls short)
5. Positioning (when physicians use it)

**Where the figures go**: if a drug has a row in the Main rivals table or a category table, don't repeat that
row's figures in its paragraph. Say what they mean for the subject asset, and add only figures that the row
leaves out, such as durability, a subgroup or another adverse event rate. The same goes for the subject asset,
in the section about it. If a drug has no such row, its paragraph carries all the figures. A program in a group
row of the Main rivals table is the exception: its figures go in its Pipeline table row, not in the group's
paragraph.

**Minor standard-of-care drugs** (one bullet of 1-2 sentences under "Other programs", in place of a paragraph
and a category table row; the usual first treatment also keeps its row in the Main rivals table): marketed
Level 2 drugs that are there only as baseline standard of care, such as older generics, and that the
subject asset is unlikely to be compared with or to replace. If unsure, write the paragraph.

**For each competitor at Level 3 or 4** (marketed: one bullet of 1-2 sentences; in development: one row in
the Pipeline table; withdrawn or failed: see below):

- Mechanism, stage, and the one point that matters

**For pipeline at Level 1 or 2** (one paragraph: 2-3 sentences late-stage, 1-2 early-stage, or its group's
paragraph if it is in a group row of the Main rivals table; every pipeline program also gets a row in the
Pipeline table):

- Mechanism, stage, key data, differentiation, timeline

**For withdrawn, at any level** (one row in the Withdrawn/Failed table, and no paragraph of its own):

- What happened, why, lessons for subject asset

**Comparing across trials**:

- Give every efficacy and safety figure with its trial, population, line of
  therapy and comparator
- Only a head-to-head trial supports saying that one drug outperforms
  another. Where the figures come from separate trials, say so, name the
  differences that matter (population, prior therapy, endpoint definition,
  length of follow-up) and don't rank the drugs on them. "Ahead of" or
  "behind" the subject asset refers to development timing, not to efficacy
  or safety

**Describe each program once**, in the section where it matters most. Elsewhere
refer to it by name, with only the point that section adds.

**Required sections**:

- Bottom line
- About the subject asset
- Main rivals against the subject asset, as one table
- SOC baseline context (what current treatment achieves)
- Adjacent targets (REQUIRED — different targets, same clinical outcome)
- Temporal projection (landscape at expected launch)
- Combination threat analysis
- Withdrawn or failed programs, with the lessons for the subject asset (say so
  if none were found)
- Gaps (say so if there are none)

## Citation rules

- Use inline markdown links: `[claim text](source_url)`
- Pull `source_url` directly from findings — do not fabricate URLs
- For licensed data, cite by number in the Sources list and say in the text
  that the figure is licensed data
- Link key claims: efficacy numbers, safety warnings, approval dates
- If a finding lacks a source, leave it out or state it in Gaps as unverified.
  Don't present it as fact
- Label launch timing and other projections as estimates, and say what they
  rest on. Only stated dates are facts

## Outputs

1. Read `waypoints/enumeration.json` and `waypoints/findings.json`
2. Determine organizational framework based on indication
3. Write `<workdir>/waypoints/competitive_map.md`
4. Search the written file for lines that start with a list marker: `-`, `*` or a number and a dot, each
   followed by a space. Lines that start with `**`, such as "As of", aren't bullets. Rewrite every bullet
   outside "Other programs", Gaps and Sources as sentences or a table row, then search again until none
   are left. Don't skip this step: first drafts usually have some
5. Update `waypoints/progress.json`, keeping the notes already in `iteration_notes`:
   ```json
   {
     "complete": true,
     "output_file": "competitive_map.md",
     "current_phase": "synthesis",
     "iteration_notes": "[the notes so far, with this phase's added]"
   }
   ```
6. Send the report path and a one-paragraph headline to the user. If the user
   asked for the map itself as the reply, send the file's text word for word
   instead. Don't reformat it, and don't break its paragraphs into lists. If the user
   asks for changes, set `complete` back to false until they're written
