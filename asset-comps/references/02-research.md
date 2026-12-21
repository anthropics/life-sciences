# Phase 2 — Research

## When

`current_phase == "research"`.

## Objective

Gather detailed information for each competitor, with subagents as SKILL.md
sets out. Focus depth on threat level — Level 1 gets
exhaustive coverage, Level 4 gets minimal.

## Target information

**Subject asset** (at Level 1 depth, for its own section and its row in the main table):

- What it is and how it works: modality, molecular design, delivery, and the
  target's role in the disease
- The technology platform it is built on, if any, and who owns it. If its
  sources name none, search for one. Then write "Not platform-based" if it is a
  conventional small molecule, peptide, protein, vaccine or antibody, or "Not
  publicly available" if its technology isn't disclosed
- The other drugs on that platform that say most about the subject asset, from
  any company and in any indication: about six at most, taken from those that
  are approved, in Phase III, failed or stopped, or closest to it in target or
  tissue. Put those in the same disease area, or that raise the same safety
  question, first. List a drug only if a source says it uses the platform. For
  each, its company, indication, stage and outcome so far (approved, endpoint
  met or missed, why it stopped, any safety signal the platform may share), each
  with its source, and any result with its trial, population and comparator. Say
  whether the platform has more drugs than these. They are evidence for or
  against the subject asset, not competitors, unless they are in this
  indication. If one is and `enumeration.json` lacks it, add it there with a
  category and threat level, count it in `coverage` and research it at that level
- Efficacy with SPECIFIC NUMBERS for each reported trial, with the
  population, line of therapy and comparator
- Safety with INCIDENCE RATES
- Dosing and route (dose, frequency, route of administration), as approved
  or as used in the latest trial
- Stage in the indication and region, and the next stated milestone, each
  with its source

For each competitor, gather (depth varies by threat level):

**All competitors**:

- Mechanism of action (detailed)
- Development stage and timeline

**Landscape (once, not per competitor)**:

- What current SOC achieves, including the share of patients reaching
  treatment goals
- Unmet needs
- Approved and in-development combinations
- Why withdrawn or failed programs stopped

**Level 1–2 (marketed and late-stage)**:

- Efficacy with SPECIFIC NUMBERS (response rates, CI, p-values), with the
  population, line of therapy and comparator, for each pivotal trial
- Safety with INCIDENCE RATES (not just "common AEs")
- Dosing and route (dose, frequency, route of administration)
- Limitations and unmet needs
- Commercial context from public filings (if marketed)
- Head-to-head data (if available)

**Level 1 same-target**:

- How mechanism differs from subject asset
- Competitive threat assessment
- Timeline risk (who's ahead)

**Level 3–4 (early-stage)**:

- Mechanism differentiation
- Key differentiator if notable

## Stopping condition

- Subject asset: mechanism, platform (with the approved, Phase III and failed
  drugs on it looked for, not a set number found), stage, next milestone,
  efficacy, safety and dosing and route researched, or those data confirmed not
  public
- Level 1 competitors: 100% researched with efficacy/safety data, or those
  data confirmed not public
- Level 2 competitors: ≥90% researched
- Level 3–4: At least identified with mechanism
- Or the budget in SKILL.md is reached. Then stop, record each competitor still
  short of its level, and anything above still missing for the subject asset,
  under `gaps`, and go on to Phase 3 with `current_phase="synthesis"`, gaps and
  all. A map with stated gaps is worth more than research with no map
- No placeholder text (TBD, Unknown) for Level 1–2 efficacy/safety. Write
  "Not publicly available" only after checking the canonical source AND
  running at least one search aimed at disproving it, as the anti-fabrication
  protocol and Absence_Claims in `00-research-standards.md` require. For trial
  results, ClinicalTrials.gov often has none posted when a paper or abstract
  exists, so search PubMed, conference abstracts and sponsor press releases
  too. Only then does it count as researched, not as a gap

## Approach

If a subagent tool is available, use it for parallel research; running the same
research yourself is the fallback for when none exists. How you organize the work is up to you — by
category, by threat level, by data source, or however makes sense for this
landscape.

When spawning subagents:

- Give each one the content of `references/00-research-standards.md`
- Pass the ACTUAL list of competitors to research (not placeholders) and the
  subject asset profile, and give one subagent the subject asset itself
- Have them end each file with an `## Anomalies` section holding their
  `anomaly_flags`, and list any PDFs worth downloading
- Tell them which sources to use (see below)
- Have them write findings to markdown files in `<workdir>/waypoints/`
  (e.g. `research-level1-[target].md`). Without subagents, write the same files
  yourself
- Spawn multiple at once for parallel execution where the tooling allows

## Sources

- ChEMBL: Drug details, mechanism, target information
- Trial registry: Trial design, endpoints, results
- FDA documents (web search on accessdata.fda.gov, then fetch): Approved
  drug labels, safety information
- PubMed: Published efficacy and safety data
- Web search: Gap filling, conference data, recent news
- Licensed data, where the user has it: Pipeline and competitor data

## Outputs

1. Complete the research, including any subagents
2. Read the research files and consolidate into
   `waypoints/findings.json` (schema in `waypoint-schemas.md`)
   and carry every quote, source and anomaly across. Add any drug on the
   subject asset's platform that is in this indication to
   `waypoints/enumeration.json` too, as set out above. Handle any PDFs that
   subagents listed, following Download_Safety
3. Check coverage — if the subject asset, Level 1 or Level 2 is short of its
   stopping condition and the budget allows, run targeted searches
4. **Checkpoint with user** before proceeding to Phase 3
5. Once the user continues, update `waypoints/progress.json`:
   `current_phase="synthesis"`, with any gaps recorded. The user's answer
   decides, even if gaps remain. On an unattended run, stay in `"research"`
   only while the subject asset is incomplete, Level 1 is under 100% or Level 2
   is under 90%, and the budget allows. On any run, once the budget is reached,
   show the summary and move to `"synthesis"` without waiting, with the gaps
   recorded
