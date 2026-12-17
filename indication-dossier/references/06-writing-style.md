# Writing Style

Write for a clinical-development reader: a physician or scientist with years in drug
development, perhaps new to this disease, who will read the dossier through before a
portfolio or trial-design discussion and come back to it to look things up. They want what
is established, how firmly, and what follows for a programme in these patients. They stop
trusting a report that reads like notes.

## Prose

Write sections 1-5 as paragraphs under the template's headings, with tables for figures that
are read side by side. A paragraph takes one question (how many patients are there?), gives
the best answer first and then what qualifies it, and says how the facts bear on each other.
A stack of one-line facts leaves that work to the reader.

- Write paragraphs of three to six full sentences, and join facts that belong together with
  the word that relates them (because, but, so, whereas, which). A sentence under ten words
  usually belongs inside its neighbour. Don't drop words to save space ("Limitations: GI
  effects, no outcome data").
- Begin a paragraph with its first fact and end it on its last. Don't open with a line that
  only announces the topic ("Genetics matters."), or close on one that restates the
  paragraph or turns it into a maxim.
- In the Summary and sections 1-5 the template's headings are the only labels. No paragraph
  or bullet there opens with a bold or italic label ("**Trend.**", "Impact:", "*Lesson:*"); the
  points this skill asks a section to cover are things to say, not labels to print. Bold is
  for a drug or trial name where its own entry begins.
- Spell out each abbreviation where it first appears, organisations, instruments and statistics
  included ("adjusted hazard ratio (aHR)"), and don't abbreviate a term used only once or twice.
- Use no bulleted or numbered lists in the Summary or sections 1-5. Like items go in a
  sentence or a paragraph, or in a table when they share the same fields.
- A table row links each source once, on the first figure taken from it, and again only where
  another source's link comes in between. The text around a table doesn't repeat its cells.

Instead of:

> **Prevalence.** Estimates vary widely. [2.1%](https://journal.example/meta-analysis). [0.8%, claims data](https://agency.example/report). Under-diagnosis is the real story.

write:

> Pooled across population studies, prevalence is [2.1%](https://journal.example/meta-analysis), but a national claims analysis finds only [0.8%](https://agency.example/report). The population studies screened everyone and the claims count only people with a coded diagnosis, so the gap suggests that most patients are never diagnosed.

The example shows form only. Don't reuse its wording or its conclusion.

## Interpretation

Give an interpretation where it follows from the facts just cited and a specialist would not
already take it for granted ("Quality calibration" in the research standards is the test; a
remark that would hold for any disease fails it). Give it once, beside its evidence, and say
whose it is: a named source's, with the link, or yours, worded as yours. Most paragraphs
need none. Give the reason for a regulator's decision (an approval, a refusal, a withdrawal)
only as the regulator or another source states it. Don't widen what a source covers: one
body's decision holds for its own jurisdiction, a guideline is not a funding decision, and a
figure applies to the population it was measured in. Don't invent a grading scheme (tiers,
"strong / moderate / thin"): say what the evidence is, such as approved, positive phase 3,
one phase 2, animal data only. Quote a source's words only where the wording itself matters:
a labelled indication, a regulator's finding, a guideline's recommendation.

## Inline citation format

Cite every factual claim, except those listed under "Don't cite" below, with an
inline markdown link: `[claim words](source_url)`. Link the fewest words that carry the claim
(the figure with its unit, the date, the status, the source's name), usually two to six, so
that the sentence reads normally with the markup taken away. Apart from numbered
references (below), write every link as `[title](url)`;
when there is no natural claim text, use the source name and document type
as the title.

Link each source once in a sentence, on the first figure or fact taken from it; the figures after
it, up to the next link, are read as coming from the same source, so order the sentence to make
that true. The linked words say no more than the source does. When a
sentence combines facts from several sources, link each source where its fact stands. Write
an inference or calculation of your own as your own ("this implies…", "by our
arithmetic…"), outside the link and not straight after it.

Use numbered references `[1]` only when citing several sources for one claim.

## What to cite

Always cite: quantitative data (prevalence and incidence, patient numbers,
efficacy metrics) · clinical endpoints and results · dates (approvals, trial
completion estimates) · safety data.

Don't cite: general medical knowledge, your own analytical interpretations,
or calculations you perform from cited inputs (cite the inputs).

## Link specificity

Link to the exact page, never a homepage.

- ClinicalTrials.gov: `https://clinicaltrials.gov/study/NCT########`
- PubMed: `https://pubmed.ncbi.nlm.nih.gov/<PMID>/` (prefer PMID over DOI redirect)
- Company: the specific press release or presentation URL

## Sources not read in full

Sections 1-5 report what is known about the disease. How the research went (tools, connectors,
queries, pages that would not open) belongs in section 6, and never in link text. "No US
incidence estimate was found" is a finding and stays in the body.

A figure, date, status or recommendation taken from a search excerpt, a
secondary summary or a copy on another site carries a dagger straight after its link,
`[23% vs 12%](url)†`, in place of "(excerpt only)", "(copy at …)" or "via a
review". A figure read in the paper's own abstract takes no dagger. Explain it once under the **Prepared** line ("† not read at its source; see section 6"); section 6 and the appendix say how each
source was read. For an approval status or a landmark trial's primary result, say it in words
as well ("according to the sponsor's release"). Do the same for a value that you read off a plot
("about 68%, read from the published curve"), since it is an estimate.

## Conflicting sources

When sources disagree, cite both and state which one you use and why:

> The press release reports [200 patients](https://sponsor.example/news/topline-results) while ClinicalTrials.gov
> shows [180 enrolled](https://clinicaltrials.gov/study/NCT00000000). The registry figure of 180 is used.

## Before finalizing

Confirm every quantitative claim, trial registry ID, date, and efficacy
figure is covered by an inline link to a specific (not homepage) URL (a connector's trial
count, which has no address, is cited as Registry_Search sets out), and that
conflicting sources are acknowledged. Do not write "studies show" without
naming the studies; do not backfill citations after writing.
