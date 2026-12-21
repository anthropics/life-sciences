# Phase 4 — Regulatory & trials research

**When:** `waypoints/biology_soc.json` exists, `waypoints/regulatory_trials.json` doesn't.

## Objective

Understand how to run clinical trials for this indication: what endpoints
regulators accept, what trials have shaped the field, and what failed.
This covers Sections 4 (Regulatory Path) and 5 (Key Trials).

## Actions

**Step 1: Endpoints regulators accept**
- Web search site:fda.gov for guidance documents specific to this indication
  (e.g., `"FDA guidance" "[indication]" clinical trial endpoints`)
- Web search site:ema.europa.eu for EMA guidelines and assessment reports for this indication
- Do the same for the regulator of each other region in `meta.json`
- Identify primary endpoints used in successful registrational trials
- Distinguish: clinical endpoints vs. surrogate endpoints vs. PROs
- For each endpoint or instrument, note what the regulator said against it as well as for it, and
  name the instrument
- Note any endpoints that are "reasonably likely to predict clinical benefit"
  (accelerated approval pathway)
- For indications without disease-specific guidance: note this, and check whether approval precedents exist before calling the path novel

**Step 2: Regulatory precedents**
- Web search site:fda.gov for approval packages related to this indication, site:ema.europa.eu for
  EU assessment reports, and the regulator of each other region in `meta.json`
- What endpoints led to approval? What trial designs were accepted?
- Which expedited, orphan, paediatric or other special programmes have been used here?
- Relevant advisory committee discussions or Complete Response Letters

**Step 3: Trial design parameters**
- Search the registry for this indication's pivotal trials to identify patterns, as
  Registry_Search in the research standards sets out. Pivotal means the trials that supported, or
  are meant to support, an approval or a change in practice: usually Phase 3, but Phase 2 or
  Phase 1/2 where patients are few, and trials of devices, procedures and behavioural treatments
  are registered with no phase at all
- List those found, with status. Open the registry record of each and take the primary endpoint
  from it. If there are more than about 15, record the total and the query, then open about 15:
  first those behind an approval, named in guidelines or among the landmark trials, then the
  largest and most recent of the rest, spread across treatment classes. Count the others, by
  class, in section 6 under "Not followed up"; if you read only part of the list, give the total
  left unopened and say which part the classes come from
- For each one opened that is completed, or active with enrolment closed, run one web search for its
  results (trial name or NCT ID plus "results"; if that finds none, the drug's code name or an
  earlier sponsor). Record in `gaps` the searches behind any result reported as not found. A registry record can lag a conference or
  press-release readout by months
- Typical trial sizes (enrollment targets)
- Typical trial durations (primary endpoint assessment timepoints)
- Common comparator arms (placebo or sham, active comparator, SOC, add-on to SOC, or an external
  control in single-arm trials), and the response or event rate seen in control arms
- The design problems particular to this indication, as guidance, advisory committees or reviews
  describe them
- Per-patient costs: run one literature search for published trial costs in this indication. Report only a figure that a cited source states; if none is found, say what was searched rather than estimating

**Step 4: Landmark trials**
- Identify the trials that shaped current SOC (usually 3-7; fewer if the field has fewer)
- For each: registry ID (NCT or other; an older trial may have none, so say so), intervention,
  sponsor, phase, key results, impact on practice
- Look each up in the registry and in the literature
- Take each landmark trial's result from its primary paper or its posted registry results, not
  from a review. If the trials connector shows that results are posted but does not return them,
  fetch `https://clinicaltrials.gov/api/v2/studies/<NCT ID>`, whose JSON includes them.
  If the literature tool does not return the primary paper, search the web for
  it; a subagent limited to one source family may step outside it for this. An identifier you
  remember (PMID, PMCID, DOI, NCT ID) may be fetched to check it, as URL_Validation allows, and
  may be cited once a tool has returned the record and its title and authors match
- If only a secondary source could be read, mark the result as `references/06-writing-style.md`
  sets out, and list it in section 6
- Where a listed trial's results have been presented but not published, find the sponsor's
  press release or conference deck through a search and read it, following the PDF rules in the
  research standards (slide decks are figure-first)

**Step 5: Notable failures**
- Identify significant clinical trial failures in this indication
- What mechanism/approach was tested? Why did it fail, and who says so (the investigators, a
  regulator, a review)? Keep apart the possible reasons: the target, the drug or dose, the
  patients enrolled, the endpoint, the control arm, conduct, safety. Search for trials stopped or
  put on hold for safety as well as those that missed an endpoint
- Lessons for future trial design that those sources drew, each with its source
- Search the literature for review articles on failed approaches

**Step 6: Write `waypoints/regulatory_trials.json`**
Follow the schema from `references/waypoint-schemas.md`. Include `trial_landscape` counts,
taken as Registry_Search sets out. Reuse those in `meta.json` only if they were counted in this
run for the same name, aliases and scope.

## Guidance

- Regulatory path information varies enormously by indication maturity:
  - Well-established: disease-specific guidance or clear approval precedents exist
  - Emerging: limited or no formal guidance, and few or no approvals to reason from
  - Novel: regulators do not yet treat it as an indication
- Record the category that fits best in `regulatory_maturity`, and what that rests on; many
  trials with no standing approval do not make a path well-established
- For landmark trials: prioritize trials that changed practice, not just
  the most recent ones. But a pivotal readout, approval, label change, withdrawal or
  Complete Response Letter from the last 24 months always belongs in the report (4.2, 5.1
  or 5.2), even if practice has not changed yet. Before writing the waypoint, run at least
  one web search for regulatory news and one for trial results in this indication, each
  limited to the last 24 months
- Three source families side by side, with subagents as SKILL.md sets out: web search of each region's regulator (site:fda.gov, site:ema.europa.eu and any other) for guidance/approvals,
  the registry for trial patterns, the literature for reviews of trial history
