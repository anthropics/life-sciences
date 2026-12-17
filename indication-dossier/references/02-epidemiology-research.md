# Phase 2 — Epidemiology research

**When:** `waypoints/meta.json` exists and the identity is settled, `waypoints/epidemiology.json` doesn't.

## Objective

Characterize this patient population: how they're identified, how many there are,
and what happens to them over time.

## Actions

**Step 1: Diagnostic criteria and population definition**
- Web search for consensus diagnostic criteria (e.g., GOLD for COPD, the McDonald criteria for multiple sclerosis)
- Identify how this population is clinically identified and distinguished from related populations
- Note if criteria are evolving or contested
- For non-standard indications: document what proxy definitions exist (research criteria,
  clinical trial enrollment criteria, expert consensus)

**Step 2: Prevalence and incidence**
- Search the literature for recent systematic reviews and meta-analyses on prevalence
- Web search for public-health agency, WHO, national registry or patient-registry data
- Capture the measure that fits the disease course, worldwide and by region, with trends over
  time: prevalence for a chronic condition; incidence or admissions and case fatality for an
  acute one; birth prevalence for a congenital one; incidence and survival for a cancer
- Give each estimate with the case definition and the population it describes (general
  population, people in care, a registry, a claims database); estimates made under different
  definitions are not comparable
- If no source counts this population directly, give the parent population's figure and the
  share, each cited, and show the product as your own arithmetic
- Note data quality: are estimates from large epidemiological studies or small single-center studies?

**Step 3: Demographics and risk factors**
- Age distribution, sex differences, racial/ethnic disparities
- Key risk factors and comorbidities
- Geographic variation if significant

**Step 4: Natural history and disease progression**
- Typical disease course (acute vs chronic, progressive vs relapsing)
- Staging systems if applicable
- Mortality and morbidity data
- Key inflection points in disease trajectory (when intervention matters most)

**Step 5: Write `waypoints/epidemiology.json`**
Follow the schema from `references/waypoint-schemas.md`. For each subsection, note coverage level.

## Guidance

- Prioritize systematic reviews and meta-analyses over individual studies
- For rare diseases, smaller studies are acceptable — note the evidence quality
- If the indication is novel or non-standard, explicitly state that epidemiology
  data is limited and explain what proxy data exists
- Literature and web side by side, with subagents as SKILL.md sets out
