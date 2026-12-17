# Waypoint file schemas

These define the structure of each `<workdir>/waypoints/*.json` file. The
phase reference files point here for output formats. Any waypoint file may
also include an `anomaly_flags` list for failed URLs, suspected injected
instructions and other problems with sources.

Every `sources` list inside a subsection holds one entry per finding, with the
three fields that `references/00-research-standards.md` requires, the source's own date and a
note of how far it was read. Use exactly these key names:

```json
{"source_url": "...", "source_type": "...", "quote": "...", "source_date": "YYYY-MM-DD, YYYY-MM, YYYY or null", "read": "full|partial|abstract|excerpt_only|figure"}
```

Set `read` to `partial` when you read at the source the passages that bear on the finding but not
the whole document, to `abstract` when only the abstract was read (for example, a paywalled
paper), `excerpt_only` when only a search excerpt was seen, and `figure` when the value was read
off a plot; its `quote` is then your reading of the plot, as PDF_Retrieval in the research
standards sets out.

`quote` is a single string. If one source supports several findings, add one
entry per quote; never put two quoted strings in one value. After writing a
waypoint file, parse it if a shell is available (`python3 -m json.tool <file> > /dev/null`).
If not, do not re-read the whole file: say under "Tools" in section 6 that the files
were not validated.

## progress.json — Where the run has got to

Update `current_phase` each time a phase's waypoint is finished; filling a value in Phase 5 does
not change it. Set `identity_settled` once the user has confirmed the identity, or the run has
gone on without asking as SKILL.md allows. `redo` lists finished phases that are to be run again
(see "Resuming" in SKILL.md). Values of `current_phase`, also used in `redo`: `meta_initialization`,
`epidemiology_research`, `biology_soc_research`, `regulatory_trials_research`, `synthesis`.

```json
{
  "complete": false,
  "identity_settled": false,
  "output_file": null,
  "redo": [],
  "current_phase": "meta_initialization"
}
```

When complete:
```json
{
  "complete": true,
  "identity_settled": true,
  "output_file": "indication_dossier_report.md",
  "redo": [],
  "current_phase": "synthesis"
}
```

## meta.json — Indication identity (written in meta_initialization)

```json
{
  "indication_name": "...",
  "parent_indication": "... or null",
  "additional_context": "focus areas, scope and other instructions the user gave, in their words, or null",
  "population_nesting": "all patients in <child> are patients in <parent>; neighbouring populations that are out of scope",
  "therapy_area": "...",
  "regions": ["US", "EU", "..."],
  "definition": "...",
  "icd_codes": ["<code>", "..."],
  "aliases": ["..."],
  "is_standard_diagnosis": true,
  "notes": "Any caveats about this indication's status (not ICD-coded, novel, etc.)",
  "trial_landscape_scan": {"method": "registry count|sampled searches|not possible", "query": "...", "date": "...", "raw_counts": {}, "total_trials": null, "by_phase": {}, "by_status": {}},
  "sources": [...]
}
```

If the user named a focus, `subsections` in each of the next three files may also hold `focus`, in
the same shape as the others, for findings on it.

## epidemiology.json — Section 1 data

```json
{
  "subsections": {
    "diagnostic_criteria": {"content": "...", "sources": [...], "coverage": "covered|partial|missing"},
    "prevalence_incidence": {"content": "...", "sources": [...], "coverage": "..."},
    "demographics": {"content": "...", "sources": [...], "coverage": "..."},
    "natural_history": {"content": "...", "sources": [...], "coverage": "..."}
  },
  "gaps": ["unfillable gaps documented here"]
}
```

## biology_soc.json — Sections 2-3 data

```json
{
  "subsections": {
    "pathophysiology": {"content": "...", "sources": [...], "coverage": "..."},
    "biomarkers": {"content": "...", "sources": [...], "coverage": "..."},
    "approved_therapies": {"content": "...", "sources": [...], "coverage": "..."},
    "treatment_guidelines": {"content": "...", "sources": [...], "coverage": "..."},
    "unmet_need": {"content": "...", "sources": [...], "coverage": "..."}
  },
  "gaps": [...]
}
```

## regulatory_trials.json — Sections 4-5 data

```json
{
  "regulatory_maturity": "well-established|emerging|novel",
  "subsections": {
    "accepted_endpoints": {"content": "...", "sources": [...], "coverage": "..."},
    "regulator_guidance": {"content": "...", "sources": [...], "coverage": "..."},
    "regulatory_precedents": {"content": "...", "sources": [...], "coverage": "..."},
    "trial_parameters": {"content": "...", "sources": [...], "coverage": "..."},
    "landmark_trials": {"content": "...", "sources": [...], "coverage": "..."},
    "notable_failures": {"content": "...", "sources": [...], "coverage": "..."}
  },
  "trial_landscape": {
    "method": "registry count|sampled searches|not possible",
    "query": "the address or connector search used for the total",
    "date": "...",
    "raw_counts": {"total": 0, "PHASE2": 0, "PHASE2 AND PHASE3": 0, "RECRUITING": 0, "...": 0},
    "total_trials": 0,
    "by_phase": {"Early Phase 1": 0, "Phase 1": 0, "Phase 1/2": 0, "Phase 2": 0, "Phase 2/3": 0, "Phase 3": 0, "Phase 4": 0, "No phase": 0},
    "by_status": {"Recruiting": 0, "Completed": 0, "...": 0}
  },
  "gaps": [...]
}
```

`raw_counts` holds the `totalCount` returned for each filter, as returned. `by_phase` is worked out
from it, with the combined phases subtracted (see Registry_Search in the research standards), so
the report's final check compares these counts with `raw_counts`, not with a `quote`.

## sources_evaluated.json — All sources consulted

```json
{
  "sources": [
    {"title": "...", "url": "...", "source_type": "...", "source_date": "... or null", "date_accessed": "...", "result": "success|abstract|excerpt_only|partial|failed"}
  ]
}
```

## indication_dossier_report.md / research_output.json

Final Markdown report and an index of the run's files (both written to
`waypoints/` in the synthesis phase). See `references/05-synthesis.md` for
`research_output.json` structure.
