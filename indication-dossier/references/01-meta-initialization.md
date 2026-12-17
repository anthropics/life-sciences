# Phase 1 — Meta initialization

**When:** first phase, or `waypoints/meta.json` doesn't exist.

## Objective

Resolve indication identity and gather basic context.
This is the foundation for all subsequent phases.

## Actions

**Step 1: Setup**
```bash
mkdir -p "<workdir>/waypoints"
```

**Step 2: Resolve indication identity**
- Web search for the indication name to confirm:
  - Standard clinical definition (if one exists)
  - ICD-10-CM and ICD-11 codes (if applicable), and the field's own classification where it has one
  - Common aliases, former names and alternative spellings; later phases search under each, because
    older sources use older names
  - Whether this is a recognized diagnostic entity or a biological state/concept
- Note: some indications are not standard diagnoses (see "Framing" in SKILL.md) —
  document this explicitly

**Step 3: Establish hierarchy**
- Identify the parent indication from the input (additional_context may contain this)
- Understand where this fits in the clinical taxonomy (therapy area, condition class)
- Note cross-cutting classifications if applicable
- Record the regions the dossier covers: the US and EU, plus any the user named and any where
  most patients live or most trials run. Later phases cover each one, as Names_And_Regions in the
  research standards sets out
- If the name covers groups that are treated or regulated differently, list them at the identity
  check and ask which to cover. With no reply, cover the whole at overview depth and say so in
  the Summary

**Step 4: Quick trial landscape scan**
- Search the trial registry for this indication, with its current name and aliases joined in one
  query as Registry_Search in the research standards sets out
- Record the total, the phase distribution and the status distribution from that query, with the
  query and date. If nothing available can count, record the trials you sampled, say that they
  are a sample, and never present a sample as a total. If the search cannot isolate this
  population (a subtype, a line of therapy, a cause), say that the count is for the broader term
- If the user revises the identity afterwards (name, aliases or scope), repeat Steps 2 and 3 for
  the new population, drop aliases that name the broader one, run this scan again and update
  `meta.json` before Phase 2
- This gives a rough sense of how mature the indication is clinically

**Step 5: Write outputs**
- Write `waypoints/meta.json` with indication identity. Put the user's focus areas and other
  instructions in `additional_context`, in their words, and add any they give later, at the
  identity check or after it: later phases, subagents and resumed sessions see only this file
- Initialize `waypoints/sources_evaluated.json`

## Guidance

- If the indication has no ICD codes or standard definition, note this clearly —
  it affects every downstream section (epidemiology data will be scarce,
  regulatory path will be novel)
- Output references: see `references/waypoint-schemas.md` for `meta.json` format
