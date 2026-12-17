---
name: indication-dossier
description: >
  Write a cited dossier on one therapeutic indication: its patients,
  epidemiology, biology, standard of care, regulatory path and key trials. Use
  when assessing a disease area for drug development or trial design, or when
  asked to "write an indication dossier", "get me up to speed on [indication]"
  or "characterize this patient population". Input is an indication name.
---

# Indication Dossier

Produces a structured research dossier on a single indication, framed as a
patient population: who they are, what drives their disease, how they're
treated today, and how clinical trials can be designed to help them. Runs as
five phases that write resumable waypoint files; after a brief identity check
at the end of Phase 1, the remaining phases run straight through.

## Framing

**Think of an indication as a patient population.** Frame everything
from the patient perspective: "Who are these patients?"; "How are these
patients identified and managed?"; population nesting: "all patients in
{child} are patients in {parent}".

Some indications don't map to ICD codes or standard disease definitions: a
biological state ("immunosenescence"), a condition no regulator accepts as an
indication ("ageing"), a population created by another treatment, or one
defined by a biomarker, a line of therapy, an age group or a care setting.
Say which kind this is. It matters for epidemiology, regulatory path and trial design.

## Inputs

- **`indication`** (required) — indication name, as broad or narrow as wanted (e.g.,
  "idiopathic pulmonary fibrosis", "paediatric Crohn's disease").
- **`additional_context`** (optional) — areas to focus on, parent
  indication, or other framing.
- **`workdir`** (optional) — where the waypoints and the final report go.
  Defaults to `indication-dossier-<slug>/`.

## Tools this skill expects

| Purpose | Tool |
|---|---|
| ClinicalTrials.gov | A clinical trials MCP server or connector, if available |
| Literature | A PubMed MCP server or connector, if available |
| Web | Web search and web fetch: regulators' guidance and approval pages (FDA, EMA), treatment guidelines from specialty societies and national bodies, public-health epidemiology pages (CDC, WHO) |
| Documents | Web fetch reads a remote page or PDF as text; see the research standards for PDFs whose figures carry the data |
| Parallel research | If a subagent tool is available, use it for Phases 2-4: one subagent per source family in a phase, each given its part of the phase's reference file, the research standards, `meta.json` and the shape of a source entry from `references/waypoint-schemas.md`. Tell each one to return findings rather than write waypoint files (as entries in that shape; if there are too many for a reply, in a scratch file outside `waypoints/`), and to return with them every URL it tried and how far it got (read in full, in part, abstract only, excerpt only, failed) and every caveat about a source. Name the tools each one should use: a subagent may not inherit the session's connectors or web tools, and one that lacks them must say so and return, not answer from memory. If one returns saying so, run its searches yourself before writing the phase's waypoint. Otherwise, running the searches yourself is only for when no subagent tool exists. Don't choose it to save time or tokens: a session working alone opens far fewer sources and reports guidelines and results that exist as not found |

If a clinical trials or PubMed connector isn't available, say so and fall back to the public sites, recording what the fallback loses. For a trial record, fetch `https://clinicaltrials.gov/api/v2/studies/<NCT ID>`, which returns the record as JSON; the `https://clinicaltrials.gov/study/<NCT ID>` page returns no trial data to a plain fetch, though it is still the link to cite. To search or count, use the addresses under Registry_Search in the research standards. For literature, use web search and pubmed.ncbi.nlm.nih.gov.

Tool names differ between products. The skill needs a way to search the web and a way to open a page it finds; connectors alone are not enough, because approvals, guidance and guidelines are read on the web. If either is missing, stop before Phase 1 and say which. The dossier rests on sources read in this run; never write it from memory.

## Output layout

```text
<workdir>/
└── waypoints/
    ├── progress.json                 # where the run has got to
    ├── meta.json                     # phase 1
    ├── epidemiology.json             # phase 2
    ├── biology_soc.json              # phase 3
    ├── regulatory_trials.json        # phase 4
    ├── sources_evaluated.json
    ├── research_output.json          # phase 5 — structured output
    └── indication_dossier_report.md  # phase 5 — the deliverable
```

Schemas for every waypoint file are in `references/waypoint-schemas.md`.
Waypoints are the resumable state; see "Resuming" below.

## Before starting

Read `references/00-research-standards.md`. It governs sourcing, the
anti-fabrication rules, and how to handle untrusted fetched content for every
phase. If the `workdir` already contains waypoints, go to "Resuming" below. Otherwise create
`<workdir>/waypoints/` and `progress.json`, and update `progress.json` after each phase.

## Workflow

The dossier is built in five phases. Only the main session writes waypoint
files. Give the research for Phases 2-4 to subagents whenever the tool exists (see Parallel
research above). It may run at the same time, but write the
waypoints in order (2, 3, 4), because biomarkers (Phase 3) inform endpoints
(Phase 4). Each time a phase's waypoint is finished: copy every URL that you or a subagent tried
in that phase into `sources_evaluated.json` with its result, failures included (the log
is the full list, not a selection); set `current_phase` in
`progress.json` to the next phase; and give a ≤200-word summary of what you
found and what's uncertain. Then go straight on. If `additional_context` in `meta.json` names
a question or area to focus on, research it in more depth than the rest, keep the findings in
the waypoint's `focus` subsection and report them in the report's Focus section.

Apart from asking before a download (see the research standards) and the questions
under "Resuming", the one stop is after Phase 1. When `meta.json` is written, show the resolved
identity (name and aliases, codes, parent, regions, what is in and out of scope; this
may run past 200 words) and ask the user to **proceed**, **revise the
identity** or **stop**. Ask even when the name is unambiguous: this is also
where the user narrows the population. If they revise it, resolve the
aliases and codes again for the new population, repeat the registry scan and update
`meta.json` before going on. Skip the question only if the request
said to run without stopping, or already named both the parent indication and
what is in and out of scope, or if the session cannot receive a reply (a
scheduled or headless run). In those cases state the interpretation you are
proceeding on and continue. Once the identity is settled in one of these ways, set
`identity_settled` to true in `progress.json`.

### Phase 1 — Meta initialization

Read `references/01-meta-initialization.md`. Resolve the indication identity:
clinical definition, ICD codes, aliases, parent indication, and whether it's
a recognized diagnostic entity. Run a quick registry landscape scan. Stand up
`waypoints/meta.json`.

### Phase 2 — Epidemiology research

Read `references/02-epidemiology-research.md`. Characterize the population:
diagnostic criteria, prevalence and incidence, demographics and risk factors,
natural history. Search the literature and the web side by side. Write `waypoints/epidemiology.json`.

### Phase 3 — Biology & standard-of-care research

Read `references/03-biology-soc-research.md`. Establish pathophysiology,
biomarkers, approved therapies, treatment guidelines, and unmet need. Three source families side by side:
literature for biology, web for guidelines, regulators' pages for
approvals. Write `waypoints/biology_soc.json`.

### Phase 4 — Regulatory & trials research

Read `references/04-regulatory-trials-research.md`. Establish the endpoints
regulators accept, regulatory precedents, typical trial design parameters,
landmark trials, and notable failures. Three source families side by side: regulators' pages for
guidance and approvals, the registry for trial patterns, literature for trial-history
reviews. Write `waypoints/regulatory_trials.json`.

### Phase 5 — Synthesis

Read `references/05-synthesis.md` and `references/06-writing-style.md`. Read
all four consolidated waypoint files. Write
`waypoints/indication_dossier_report.md` — narrative sections in the order
the synthesis reference specifies, with inline citations per the style guide
— then open it again and edit it (Step 3 of the synthesis reference), and write
`waypoints/research_output.json`. Before writing, list the single values
still missing from waypoint fields (an approval year, an NCT ID, a primary
endpoint, a decision date) and try one targeted look-up for each. Do not open
new research threads in this phase: anything broader than a single value, name
in section 6 rather than filling it. The exceptions are a focus that no waypoint covers yet and
the test of "not found" statements in the edit step.

## Resuming

If the `workdir` already contains waypoints, read `progress.json` and keep it; never start a
fresh one. A phase is complete if its waypoint file exists and is whole (it parses as JSON) and
the phase is not listed in `redo`, with two exceptions: Phase 1 also needs `identity_settled` to
be true, and Phase 5 needs `complete` to be true. If `progress.json` is missing, unreadable or
lacks these flags, fill it in from the files: the identity counts as settled if
`epidemiology.json` exists, the report as unfinished, and `redo` as empty.

List which phases are complete, show the meta summary, and, unless the request already says, ask
the user which phase to run next. If the session cannot receive a reply, resume from the first
incomplete phase and say so. Never overwrite a whole waypoint without confirmation; filling a
missing value in Phase 5, with its source, is not overwriting. Add any new instruction to
`additional_context` in `meta.json`.

- If only the identity is unsettled, don't repeat Phase 1: show it and ask, as after Phase 1. If no
  reply can come, state the interpretation, set `identity_settled` and go on to Phase 2.
- If the report exists but `complete` is false, and `synthesis` is not in `redo`, do Step 1 of the
  synthesis reference (load the waypoints) and read the style guide, finish the report if it is
  cut off, then go on from Step 3.
- To run a phase again, first list it in `redo`, with `synthesis`. Whenever you list anything
  there, set `complete` to false and `output_file` to null. Say what in the later phases rests on
  it, ask which of them to redo, and list those too. With no reply, keep them and note in their
  `gaps` that they rest on the earlier version.
- When a phase in `redo` starts, rename its old file (add `_old` and the date, and a number if that
  name is taken), and take the phase off the list once the new file is written. Copy `meta.json`
  instead of renaming it, so that `additional_context` is kept. For `synthesis` the files are the
  report and `research_output.json`; take it off the list as soon as both are renamed, since
  `complete` then shows that the report is unfinished.
- If the user changes or narrows the population, all the research is about other patients: set
  `identity_settled` to false, list all five phases in `redo`, set `sources_evaluated.json` aside
  in the same way, and start from Phase 1, asking about the identity as usual.
- If the user adds a focus, list `synthesis` in `redo`; Phase 5 starts by researching it.
