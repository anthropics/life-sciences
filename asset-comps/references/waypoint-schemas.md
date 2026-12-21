# Waypoint schemas

All waypoint files live in `<workdir>/waypoints/`. They are the resumable
state for the skill — read them on startup, write them after each phase.

## `progress.json`

Loop control (REQUIRED — write after every phase / revision).

```json
{
  "complete": false,
  "output_file": null,
  "current_phase": "enumeration",
  "iteration_notes": "[running log of what each phase did and the choices made]"
}
```

Add to `iteration_notes` at each write. Never drop or replace what's there.

When complete:

```json
{
  "complete": true,
  "output_file": "competitive_map.md",
  "current_phase": "synthesis",
  "iteration_notes": "[the notes so far, with this phase's added]"
}
```

## `enumeration.json` (Phase 1)

All competitors found.

```json
{
  "subject_asset": {
    "name": "<asset>",
    "company": "[company]",
    "indication": "[the indication; add (assumed) only if the run chose it]",
    "target": "[primary target]",
    "mechanism": "[mechanism class]",
    "stage": "[development stage in the indication, with region]",
    "key_data": "[headline clinical data]",
    "stated_timeline": "[company-stated milestones, or Not publicly available]",
    "sources": [{"source_url": "[URL]", "source_type": "[type]", "quote": "[verbatim]"}]
  },
  "competitors": [
    {
      "name": "[drug name]",
      "aliases": ["[code name, brand name or a regional partner's name]"],
      "company": "[company]",
      "target": "[target]",
      "mechanism": "[mechanism]",
      "stage": "[stage in the subject asset's indication: Preclinical/Phase I/Phase II/Phase III/Under review/Marketed/Withdrawn/Discontinued]",
      "stage_region": "[region(s) where that stage holds: US, EU, China, Japan, global...]",
      "stage_source_url": "[URL]",
      "other_stages": "[higher stages in other indications or regions, e.g. Marketed in [indication] (EU), or none]",
      "category": "[same_target|target_specific_soc|baseline_soc|adjacent_mechanism|other_pipeline|withdrawn_failed]",
      "threat_level": 1
    }
  ],
  "threat_summary": {
    "level_1": ["drug1", "drug2"],
    "level_2": ["drug3"],
    "level_3": ["drug4"],
    "level_4": ["drug5"]
  },
  "anomaly_flags": ["what failed or couldn't be found, and why it matters"]
}
```

## `findings.json` (Phase 2)

Accumulated research findings (written/updated in research phase).

```json
{
  "researched_on": "[YYYY-MM-DD, or the first and last day if enumeration and research took several]",
  "subject_asset": {
    "name": "<asset>",
    "mechanism": "[what it is, how it works and the target's role in the disease]",
    "platform": {
      "name": "[platform and its owner, or Not platform-based, or Not publicly available]",
      "other_drugs": [
        {
          "name": "[drug name]",
          "company": "[company]",
          "indication": "[indication]",
          "stage": "[stage, with region]",
          "outcome": "[approved, endpoint met or missed, why it stopped, any safety signal the platform may share; any result with its trial, population and comparator]",
          "sources": [
            {
              "supports": "[use of the platform, indication, stage, outcome...]",
              "source_url": "[URL]",
              "source_type": "[type]",
              "quote": "[verbatim]"
            }
          ]
        }
      ],
      "more_drugs": "[whether the platform has drugs not listed here, and how many if a source says]"
    },
    "stage": "[stage in the indication, with region]",
    "next_milestone": "[company-stated milestone, None if the program has stopped, or Not publicly available]",
    "efficacy": ["[entries in the same shape as a competitor's efficacy]"],
    "safety": "[an object in the same shape as a competitor's safety]",
    "dosing_route": {
      "dose": "[dose and frequency]",
      "route": "[oral/IV/SC/...]",
      "basis": "[approved label or the trial it was used in]",
      "source_url": "[URL]",
      "source_type": "[type]",
      "quote": "[verbatim]"
    },
    "other_sources": [
      {
        "supports": "[field the source backs: mechanism, platform name, more_drugs, stage, next_milestone...]",
        "source_url": "[URL]",
        "source_type": "[type]",
        "quote": "[verbatim]"
      }
    ]
  },
  "landscape": [
    {
      "topic": "[soc_outcomes|unmet_need|combinations|failure_reason]",
      "claim": "[finding]",
      "source_url": "[URL]",
      "source_type": "[type]",
      "quote": "[verbatim]"
    }
  ],
  "competitors": [
    {
      "name": "[drug name]",
      "aliases": ["[code name or brand name]"],
      "company": "[company]",
      "stage": "[stage in the indication, with region; other indications or regions noted separately]",
      "timeline": "[stated milestones, and whether it is ahead of, level with or behind the subject asset in development]",
      "mechanism": "[detailed mechanism of action]",
      "efficacy": [
        {
          "primary_endpoint": "[endpoint]",
          "population": "[population and line of therapy]",
          "comparator": "[comparator]",
          "result": "[specific numbers with CI if available]",
          "trial": "[NCT# or trial name]",
          "head_to_head": "[true/false]",
          "source_url": "[URL]",
          "source_type": "[type]",
          "quote": "[verbatim]"
        }
      ],
      "safety": {
        "trial": "[NCT# or trial name, or the label]",
        "population": "[population and line of therapy]",
        "comparator": "[comparator]",
        "key_aes": [{"ae": "[name]", "incidence": "[X%]"}],
        "black_box": "[true/false/none]",
        "source_url": "[URL]",
        "source_type": "[type]",
        "quote": "[verbatim]"
      },
      "dosing_route": {
        "dose": "[dose and frequency]",
        "route": "[oral/IV/SC/...]",
        "source_url": "[URL]",
        "source_type": "[type]",
        "quote": "[verbatim]"
      },
      "limitations": "[practical barriers, patient populations not served]",
      "positioning": "[line of therapy, typical patient]",
      "commercial": "[if marketed: publicly reported sales or market share]",
      "differentiation_vs_subject": "[how it compares to subject asset]",
      "other_sources": [
        {
          "supports": "[field the source backs: mechanism, limitations, commercial...]",
          "source_url": "[URL]",
          "source_type": "[type]",
          "quote": "[verbatim]"
        }
      ]
    }
  ],
  "coverage": {
    "subject_asset_complete": false,
    "level_1_researched": 5,
    "level_1_total": 5,
    "level_2_researched": 8,
    "level_2_total": 10,
    "gaps": ["drug X - missing efficacy data", "subject asset - platform not researched"]
  },
  "anomaly_flags": ["what failed or couldn't be found, and why it matters"]
}
```

For licensed records, follow the `licensed` exception in
`00-research-standards.md` in place of `source_url` and `quote`.

## `competitive_map.md` (Phase 3)

Final output. Markdown structure is specified in
`references/03-synthesis.md`.
