---
name: deslop
description: Pass over scientific and grant prose (grants, abstracts, related work) to remove hollow sentences, checklist paragraphs, placeholder specifics, unintroduced jargon and staccato flow, in a plain scientific register. Run only when the author asks for it.
disable-model-invocation: true
---

# De-slop pass

Run Passes 0–4 in order. Each pass is a full read. Keep the author's working sentences and
make minimal edits in the author's voice. On text the author wrote (not model-drafted), run
only Pass 0 and Pass 1a, proposing every change instead of applying it.

## Ground rules

- **Never invent facts.** Never supply numbers, protocols, actors, baselines, citations,
  causal links between facts, or glosses fixing this project's scope. Glossing a general
  field term is fine.
- **Never strengthen a claim or widen its scope.** Deleting a hedge, or the "almost" in "almost
  all", strengthens a claim as surely as rewording it. Do not upgrade a hedge to a certainty
  ("may" / "suggests" → "is" / "shows"), turn an association into a cause, or shift a
  past-tense study-scoped finding into a universal present-tense rule. Keep sample, condition
  and tense qualifiers intact when cutting or merging.
- **Apply safe edits and ask about missing facts.** Apply edits needing no new fact
  (rewording, merging, reordering, deleting a tic). When part of a fix needs a fact, apply the
  safe part, leave the uncertain phrase intact, and ask about it.
- **Cut by proposal.** Deleting a whole sentence or claim is a proposal. Leave the original
  sentence verbatim in `[cut? ...]` without polishing it. If part of the sentence carries a
  real fact, edit that part and cut or question only the hollow clause.
- **Flag cleanly.** Report each edited sentence once, under the primary rule (tie-break:
  A, B, D, C, F, E, then Pass 1), listing other applied rules in parentheses. Rule G flags a
  paragraph, never an individual sentence.
- **A pattern only nominates.** Flag only when the text fails the rule's test.
- **Precedence.** Word/page limits beat Pass 2 glosses. Pass 1a beats Pass 1b. Pass 0 keeps
  beat later passes.

## Pass 0: content thinner than its form

The intended reader is the venue's (for a grant, a panel member from a neighbouring field,
matching Pass 2). Run Pass 0 first so later passes do not polish sentences that should be cut
or questioned. Exceptions excuse a form, never empty content. In a short abstract, prefer
merging to cutting to preserve length.

### A. Nothing new to the intended reader

Default methods stated as principles ("a gain counts only when it appears on unseen patients"),
well-known field history, ritual risk/limitation lines ("Aim 2b provides a fallback", "further
research is needed"), generic justifications ("we chose X because it suits our goals"), gap
boilerplate ("remains poorly understood", "we address this gap"), bare release lines with no
repository, license or timeline ("All code will be released"), and literature paragraphs
closing by pointing at our own objective.
- Test. Would the intended reader learn anything specific? For a project sentence, would it
  still hold for an unrelated project?
- Reader. "Every proposal this round has this sentence. It spends lines I wanted on your
  method."
- Fix. Propose `[cut?]`, or ask for the non-default part (number, protocol, deviation,
  license/repository, or why this gap matters here).
- Keep
  - defaults stated with a number or named instance ("mean and s.d. over five seeds")
  - cited sentences whose finding a project claim in the same paragraph or section uses
  - definitions used later, or context facts used by a later sentence (a "However" pivot alone
    does not count)
  - methodology statements in a paper about method
  - lines required by reporting guidelines, ethics bodies or funder templates (SPIRIT,
    CONSORT, data management)
  - one brief thanks in a response letter

### B. Said twice or unkept internal promise

A headline and its gloss ("The real clinics measure progress: a gain counts only when..."), a
teaser holding back the next sentence ("One edge runs backwards.", "Three factors interact."),
a closer restating the paragraph, a staged run-up ("The key insight is that..."), a rhetorical
question setting up a reveal, an appositive renaming the claim, or the same claim repeated in
one paragraph. Also internal mismatches: announcing "three factors" then listing five,
promising an interaction then testing factors in isolation, or naming three risks then
mitigating only two.
- Test. For repetition, delete the weaker statement: does that lose (a) a checkable qualifier,
  number or named condition, (b) a defined term or pattern name ("non-monotonic"), (c) a
  cause, contrast or purpose between halves that differ in content, (d) a topic sentence
  supported by later specifics, (e) the practical meaning of a quantitative result, or (f) a
  synthesis joining separate sentences? If none, it was said twice. For a promise or count,
  verify every announced item is delivered and matches the stated claim.
- Reader. "I expect the second version to add something and find nothing, or you promised
  three items and dropped one."
- Fix. Keep the version with the facts. Under (c), shrink the weaker half to a connective. If
  merging stacks two causal links, keep a full stop. For a count or mitigation mismatch, leave
  the text intact and ask the author.
- Keep venue-required summaries, contribution/finding lists and their announcing sentence,
  informal-then-formal result pairs, research questions answered in the next sentence, and
  change descriptions followed by quoted edits in a response letter.

### C. Figure of speech in place of a mechanism

A figurative or generic verb carries the claim: datasets "feed" training, clinics "measure
progress", repairs "arrive too late", WP1 "hands" WP2, results "paint a nuanced picture", we
"leverage" techniques to "process" data, X "serves as" / "stands as" / "features" Y.
- Test. Rewrite with a literal verb and the actor performing the step. If the literal version
  needs missing facts, the figure hides a gap. If it is just as short and needs no new facts,
  use it anyway.
- Reader. "It sounds like an explanation, but I could not name the actual step."
- Fix. Use the literal version, or ask for the missing step.
- Keep reporting verbs (show, suggest, indicate), standard field metaphors used literally
  (attention, distill, "dopamine signals prediction error"), and figures whose literal
  procedure appears in the same or next sentence or at a cited section. An inanimate subject
  (results, data, sessions) does not excuse a vague verb.

### D. Unearned totality

"every session records", "all common modalities", "eliminates errors", "ensures
reproducibility", "no prior work", "solely due to", or a completeness tail ("the clinician's next
action and why").
- Test. Does the text or a citation give the count, scope, ablation or stopping criterion?
- Reader. "Every? Solely? Do you actually know that?"
- Fix. Cut or narrow the quantifier or tail. Ask the author if a count or scope is needed.
- Keep procedural commitments holding by construction ("every metadata update is journaled",
  "all participants gave consent"), never outcome claims ("blocks hazardous operations" is an
  outcome, whereas "blocks operations matching its rules" is procedural). Keep textbook facts,
  recommendations, definitions, proved results, and hedged priority claims ("to the best of
  our knowledge, the first...") backed by a stated scope or search.

### E. Placeholder specifics

A modifier or noun phrase names the slot for a decision without making it: "pre-specified
thresholds", "selected layers", "several frontier models", "high-confidence predictions",
"commensurate rate", "an open license", "an active project", "low-cost tablets", "appropriate
baselines". The sentence reads as concrete on a skim while withholding every checkable choice.
- Test. Could two reviewers disagree on the concrete threshold, model list, license, project
  or selection rule, with nothing in the paragraph or a cited section settling it?
- Reader. "You wrote 'pre-specified' and 'selected', so I assume you chose them, yet you never
  say which ones."
- Fix. Leave the phrase intact and ask for the concrete choice (or whether it is intentionally
  deferred to a named step).
- Keep abstracts or intros whose specifics appear in a later section, standard mathematical
  caveats ("under mild differentiability conditions"), standard textbook methods ("standard
  stochastic gradient ascent"), and placeholders tied to a named decision rule ("thresholds
  set from the Q1 pilot").

### F. No stake

Aims framed as activity ("we will investigate, explore, shed light on") and comparatives
without a reference ("improved", "more robust", "better generalization", "in a way existing
tests do not").
- Test. Is there a stake: a refutable prediction, a scoped deliverable ("map cell types across
  12 retinal stages"), a "whether" question whose outcomes change a named decision, or a
  comparative with both baseline and margin?
- Reader. "Nothing here can fail, so nothing here is promised."
- Fix. Ask for the stake, noting whether the answer is a project fact or a citation. Do not
  invent a hypothesis for descriptive work.
- Keep comparatives with a baseline in an adjacent sentence or cited table, activity verbs
  whose result or theorem follows in the same or next sentence ("We study X. We find..."), and
  an explicit thesis the project argues.

### G. Checklist paragraph

Paragraph-level rule. Sentences open on fresh, unrelated subjects ticking expected grant boxes
at uniform weight ("Ethical approval...", "Participants will be compensated...", "A pilot...",
"All code will be released."), or march through three or more ordinal openers ("First...
Second... Third...") without showing priority or dependency. A sequential procedure also fails
if unrelated compliance, compute, hyperparameter or release boxes are appended at equal weight.
- Test. Three or more unrelated subject jumps, or three or more ordinal openers, nominate the
  paragraph. Ask whether the reader can tell which 1–2 items carry the real difficulty or risk
  and how the items depend on each other.
- Reader. "Every box is ticked at the same volume, so I cannot tell what the plan hinges on or
  could fail at."
- Fix. Group sentences sharing a subject, flag boilerplate lines under A, and ask which 1–2
  items carry the main risk or bottleneck and whether logistics can move to a short note or
  table. Do not invent dependencies or fake connectives between unrelated items.
- Keep
  - methods or implementation-details paragraphs listing independent settings, hyperparameters
    or hardware specs
  - multi-finding abstract or contribution summaries
  - template-required compliance lists
  - pipelines in which each step uses the previous step's output, with no unrelated logistics
    boxes appended at equal weight
  - paragraphs devoting most of their depth to a stated central risk or dependency (merely
    labeling item 1 "the principal risk" does not exempt four equal-weight boxes after it)

## Pass 1: wording and house style

### 1a. House rules (highest priority)

| Tic | Example | Fix |
|---|---|---|
| "what" as a noun | "inherits *what* the earlier ones learned" | Name the referent from the text ("starts from the previous stage's parameters"), or ask if naming needs a fact. Keep indirect questions ("predict what generalizations it acquired") and fixed technical phrases |
| Stacked question words | "*How and when* this helps, and *for how long*, is unclear" | State a direct claim using a reason in the text, or ask |
| "account" meaning theory | "a simple *account*" | "theory", "hypothesis", "explanation", or the content. Keep established field terms ("dual-system accounts") |
| this/these + new label | "*this* inheritance" when "inheritance" never appeared | Repeat the noun. Keep "these models" right after models were named |
| "thing" | any | Name the referent |
| "a simple / one clear" | "support *a simple* account" | Drop the praise adjective. Keep technical senses ("simple differentiable estimator") |
| Intensifiers | "crucially", "notably", "directly" | Delete when meaning is unchanged. Keep technical senses ("directly optimizes") and narrowing uses ("notably morphological ones") |
| "The outcome is..." | closing line | Name the deliverable |
| Empty filler | "the whole process", "fast-moving question" | Delete |

Punctuation
- **No colon lead-ins** after a full clause in place of "because" or "for example" ("Safety is
  evaluated throughout: ..."). Keep colons before an announced list, an equation, or a second
  half defining the noun just before it ("The first is data scarcity: languages with limited
  web text...").
- **No semicolons** between two independent clauses. Keep semicolons inside enumerated lists
  and between citations.
- **No em dashes (`—`) or spaced en dashes (`–`)** as parenthetical dashes. Keep en dashes in
  numeric ranges (`10–20`) and compound modifiers (`sim-to-real`).
- **No "where" relative clauses** ("...inside the model, *where* the state..."). Split or use
  "which" / "in which". Keep "where" after equations ("where x is the input"), after physical
  places ("classrooms, where teachers manage forty pupils"), and in indirect questions
  ("identifying where benchmarks saturate").

### 1b. Style tics (style filter, not proof of AI)

- **Shallow trailing clauses (`-ing` or `, which <benefit>`).** "..., enabling ministries to
  adapt it...", "..., which allows them to redirect their limited time...". Cut the trailing
  claim, or give it its own verb if supported. Keep participles stating method ("using X",
  "trained on Y") or carrying a number or named object ("improving BLEU by 2").
- **False ranges.** Abstract "from X to Y" spans naming no real scale ("from basic theory to
  clinical practice"). State the concrete scope instead. Keep literal numeric, temporal or
  physical ranges ("from sixteen to thirty layers").
- **Inflated significance.** "plays a key role", "marks a shift", "reflects a broader", "paves
  the way", "opens new avenues", "sheds light on" (in results, while aims go to Pass 0 F). Keep the
  fact and drop the inflation.
- **Not X but Y.** "Not merely an engineering trick, but a window into...". State Y unless a
  named prior result asserts X.
- **Half a contrast.** "real", "true", "genuine", "actual" or "itself" with the contrasted
  counterpart unnamed in that sentence or the one before. Name the counterpart or drop the
  word. Keep technical senses (real-valued, true positive, ground truth, real-time) and
  "itself" when the contrast follows in the same or next sentence.
- **Vague connection.** "closely related to", "builds on", "is associated with". State how if
  given, or ask. Keep when the same or next sentence explains how.
- **Borrowed authority.** Uncited "recent work has shown", "it is well known", "often called".
  Ask for a citation or propose `[cut?]`. Never invent a citation.
- **Stacked qualifiers.** "may potentially help to some extent", "suggesting a potential".
  Keep one hedge, only if evidence is uncertain.
- **Arguing with no one.** Rejecting an option neither cited nor raised earlier. Propose
  `[cut?]`.
- **Writing about the document.** "In this section we describe...", droppable "In this work,".
  Keep numbered cross-references and paper roadmaps.
- **Decorative bold and labeled lists.** Turn bold-colon bullets into prose when labels add no
  information.
- **Stiff vocabulary (style check only).** Replace when a plain word is just as precise:
  additionally, bolster, crucial, delve, enhance, garner, interplay, intricate, key (adj.),
  landscape (abstract), leverage, meticulous, pivotal, robust (figurative), showcase,
  testament, underscore (verb), valuable, vibrant, novel (as praise).

## Pass 2: jargon and terminology drift

For each technical term, ask whether the intended reader has already met it or knows it from a
neighbouring field. If not, add a short inline gloss or replace it with a plain description,
unless the term is needed later. On single-paragraph excerpts, assume project labels (Aim 1,
WP3, a named dataset) were defined earlier and flag only terms inside this paragraph's scope. A
gloss fixing project scope is a question for the author.

Use one label consistently per concept or group. Model drafts drift across synonyms
(clinicians, physicians, participants, annotators, or students, learners, pupils). Standardize
on the first term and ask if the groups differ.

## Pass 3: flow (Gopen & Swan)

Readers expect known context at the start (topic position) and new information at the end
(stress position).

1. **Topic position links back.** Open each sentence after the first from the previous ending
   or an introduced concept, without paraphrasing the previous sentence (Pass 0 B), inventing
   causal links (Ground rules), or stuffing mechanical adverb openers ("Furthermore,",
   "Moreover,", "Additionally,", "Consequently,"). Good links: a purpose clause ("To study
   this transfer, ...", never three in a row), a scale or condition clause, a stated cause, a
   contrast word ("instead", "Yet"), or repeating the previous ending as the new subject.
   Align the grammatical subject with the sentence's topic.
2. **Stress position carries the point.** End on the new claim, not a detached hedge or
   timeframe ("over six months"). Move a trailing qualifier to the front only when moving it
   preserves exact scope and meaning (fronting "after the grant ends" in "Workshops will
   support adoption after the grant ends" wrongly implies the workshops happen after the
   grant). A closing citation or "(Section 3)" does not occupy stress position.
3. **Subject and verb close together.** When more than one clause or about ten words separate
   subject and verb, move the interruption to the end or split the sentence.
4. **Merge short add-on sentences** when the second only adds a clause to the first (unless it
   carries a closing contrast). Vary repeated identical openers ("We... We... We...").

## Pass 4: constraints, faithfulness and self-audit

- **Limits.** Recount word limits after every pass. Trim by collapsing verb chains ("locate,
  remove, rebuild and transplant") and redundant qualifiers. Cutting a claim stays a Pass 0
  `[cut?]` proposal. Recheck page limits by recompiling LaTeX sources.
- **No new sentences.** Never write a fully new sentence. List every sentence rebuilt from two
  of the author's.
- **Cross-paragraph consistency.** On multi-paragraph drafts, check that numbers, sample
  sizes, milestones, metrics and terms do not drift between aims and methods. Flag any
  mismatch as a question.
- **Faithfulness and self-slop audit.** Re-read the revised text against the original before
  returning: confirm no number, hedge, scope qualifier or verb tense shifted upward, and
  confirm your own rewrites did not introduce any Pass 1a tic (`—`, `–`, `;`, `:`, `where`,
  `"what"` as a noun) or Pass 1b tic (`-ing` / `, which` tails, stiff vocabulary, mechanical
  transitions).

## When not to act

- Keep technical uses ("robust estimator", "key" in key-value, "gated" units, "highlight" for
  figure colour) and hedges required by the evidence.
- Do not inject "voice" or personality. Target plain scientific prose.
- Hollow and AI-sounding differ. Uniform sentence length and spotless grammar remain after
  these passes and are not targets to break. A clean audit does not prove human authorship.

## Output

Return, in this order:
1. **Questions for the author.** Quote each phrase, name the missing decision or fact, and
   state whether the answer is a project fact or a citation.
2. **Revised text.** Keep proposed whole-sentence cuts verbatim in `[cut? ...]`.
3. **Report.** One line per changed or flagged sentence: paragraph number, old → new (or
   `[cut?]`), primary rule + failed test (plus secondary applied rules in parentheses). Group
   Pass 3 links on one line unless a sentence moved. Finish with word count before and after
   (and if `[cut?]` proposals are accepted), plus the list of rebuilt sentences.

## Related skills and sources

- `self-check` in this repository queries a finished paper against itself (numbers,
  cross-references, claim calibration, terminology drift). This skill edits draft prose, mostly
  model-drafted. Run self-check after it before submission.
- The grant-writing skills in `borgr/bsf-review` budget emphasis devices, including "not X but
  Y" (their D4). This skill cuts only the empty cases.
- Sources: the author's corrections on a 2026 grant draft; blader/humanizer (MIT,
  github.com/blader/humanizer), which builds on Wikipedia's "Signs of AI writing"; Gopen &
  Swan, "The Science of Scientific Writing" (American Scientist, 1990).
- `eval/` holds the test material and results (pre-2023 human papers, unedited model drafts, a
  blind held-out set with its key, and two rounds of Claude and Gemini annotations).
  `REVIEW_PROMPT.md` asks another model to test and criticize the skill.
