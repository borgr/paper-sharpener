---
name: deslop
description: Pass over prose (grant text, abstracts, related work) to remove AI-style tics, unintroduced jargon and staccato flow, in a plain scientific register. Run only when the author asks for it.
disable-model-invocation: true
---

# De-slop pass

Run these passes in order on the text you are given. Each pass is a full read. Change
wording, not claims. Keep the author's own sentences where they already work
([[edits-keep-author-voice]]). This pass is mainly for text Claude drafted.

Sources: the author's own corrections (a 2026 grant draft); the pattern catalog in
blader/humanizer (MIT, github.com/blader/humanizer), which builds on Wikipedia's "Signs of AI
writing"; and Gopen & Swan, "The Science of Scientific Writing" (American Scientist, 1990).

## Pass 1: empty words

### 1a. The author's own list (highest priority)

| Tic | Example | Fix |
|---|---|---|
| "what" as a noun | "inherits *what* the earlier ones learned", "changes *what* transfers" | Name the thing: "starts from the previous stage's parameters", "changes transfer" |
| Stacked question words | "*How and when* this helps or hurts, and *for how long*, is unclear" | A direct claim with a reason: "Stages are chosen by trial and error, because no theory predicts which capacities pass between stages or how long their benefit lasts" |
| "account" | "a simple *account*", "*this account*" | "theory", "hypothesis", "explanation", or the content itself ("depend on two factors, …") |
| this/these + noun pointing back | "*this* inheritance", "*these* findings" | Name the noun again, or rephrase so the reference is clear |
| "thing" | any | Name it |
| "a simple / one clear" | "support *a simple* account" | Drop the adjective and state it |
| Intensifiers | "directly", "crucially", "notably" | Delete |
| Vague framing verbs | "serve as a testbed for", "matter wherever", "the separate problem of" | Say what is tested or where it applies |
| "The outcome is…" | closing line | "The project will produce…" |
| "the whole process", "fast-moving question" | | Drop the filler |
| A claim without its reason | "the head start comes from the transformer body" | Add the reason: "survives a reset of the embeddings, so it resides in the transformer layers" |

Punctuation: no colon lead-ins ("X: cases where…"), no semicolon chains, no em dashes. Avoid
"where" relative clauses ("…inside the model, *where* the state…"); split the sentence or
use "which".

### 1b. General AI patterns that occur in scientific prose (from humanizer)

- **Overused words.** Watch for: additionally, align with, bolster, crucial, delve, enhance,
  garner, highlight (verb), interplay, intricate, key (adjective), landscape (abstract),
  meticulous, pivotal, robust (figurative), showcase, testament, underscore (verb),
  valuable, vibrant, novel (as praise). Replace each with the plain word or the fact. A
  cluster of these is a strong sign; one alone is weak.
- **Inflated significance.** "plays a key role", "marks a shift", "reflects a broader",
  "paves the way", "opens new avenues", "sheds light on". Keep the fact and drop the
  significance. End a paragraph on its last concrete claim, not on an outlook.
- **Not X but Y.** "This is not merely an engineering trick but a window into…" The negative
  half names something no one claimed. State Y. Keep the contrast only when a reader really
  believes X (e.g. a named prior result).
- **Forced triads.** Three items, adjectives or examples where the content has two or four.
  Check that each item adds a distinct idea; otherwise cut or merge. Keep real lists, such as
  the three languages or three RQs.
- **Shallow -ing phrases.** "…, highlighting the importance of transfer", "…, enabling
  future work". Cut the phrase, or turn it into a supported claim with its own verb.
- **Vague connection.** "X is closely related to Y", "builds on", "is associated with". Say
  how: X uses Y's method, X disproves Y, X extends Y to Z.
- **Borrowed authority.** "Recent work has shown", "it is well known". Cite the paper or cut.
- **Avoiding is/are/has.** "serves as", "stands as", "boasts", "features". Use the simple
  verb.
- **Stacked qualifiers.** "may potentially help to some extent". Keep one hedge, and only
  where the evidence is uncertain.
- **Staged run-up.** "Importantly, …", "It is worth noting that…", "The key insight is
  that…". Delete the run-up and state the point.
- **One-line closers.** A short sentence that restates the paragraph for emphasis. Cut it
  unless it adds a fact.
- **Arguing with no one.** A sentence rejecting an option nobody proposed. Remove it.
- **Writing about the document.** "In this section we describe…", "As discussed above…".
  Cut unless the reader needs the pointer to navigate.
- **Decorative bold and labeled lists.** Bold labels with a colon on every item; turn them into
  prose when the labels carry no information.

## Pass 2: jargon before it is introduced

For each technical term, check whether the reader has already met it in this text. If not,
either give a short gloss inline or replace it with the plain description, unless the term
is needed later.

Examples that were replaced:
- "synthetic, para-linguistic or non-target-language data": "artificial languages, part-of-speech sequences or another natural language"
- "full grids of runs are affordable": "we can train every combination of conditions"
- "the recipient": "the stage-B model" (use the label already defined)
- "looped, latent computation": "a looped model, which repeats its layers to perform the steps internally"
- "pre-pretraining", "latent reasoning": "training models to reason in hidden states"
- "addressability" (named, then explained): keep only the explanation

Prefer labels the text has already defined (stage A, stage B, RQ1) over new synonyms. Once a
term is chosen, use the same term every time; a new synonym makes the reader think it names
a new thing.

## Pass 3: flow (Gopen & Swan)

Readers expect each sentence to begin with information they already have (the topic
position) and to end with the new or important information (the stress position).

1. **Topic position links back.** Each sentence should start from the end of the previous
   sentence or from a concept already introduced. A sentence that opens with a fresh,
   unrelated subject leaves a logical gap and makes the text read staccato. Link it with:
   - a purpose clause: "To study this transfer, we train…"
   - a scale or condition clause: "At this scale we can…", "If the explanation holds… If it fails…"
   - a cause: "Because RQ2 covers…"
   - a contrast or continuation word: "instead", "also", "therefore", "Yet"
   - the previous sentence's last concept as the new subject: "…in hidden states. Looped
     transformers *also compute in hidden states*, by…"
2. **Stress position carries the point.** End the sentence on its new claim, not on a
   citation list, a hedge or a trailing qualifier. Move "in our preliminary experiments" or
   "for small models" to the front.
3. **Subject and verb close together.** Do not put a long interruption between the subject
   and its verb; move it to the end or a separate sentence.
4. **One topic per sentence.** The grammatical subject should be what the sentence is about.
5. **Merge short sentences** when the second only adds a clause to the first. Vary openings
   when several sentences in a row start with the same subject ("We… We… We…").

## Pass 4: constraints

- Recount any word limit after every pass (e.g. a 250-word abstract). Trim by merging
  lists of verbs ("locate, remove, rebuild and transplant the circuits") and by dropping
  restated qualifiers, not by cutting claims.
- Recheck any page limit by rebuilding.
- Write new sentences only when built on the author's text; flag fully new sentences for the
  author to read ([[grant-help-no-content]]).

## When not to act

- A pattern match is a reason to look, not proof. Leave a sentence that is clear, specific
  and in the author's voice, even if it contains a listed word.
- Keep technical uses: "robust estimator", "key" in key-value, "gated" units, "highlight"
  in a figure caption describing colour.
- Keep real lists of three, real contrasts with a stated prior belief, and hedges the
  evidence requires.
- Do not add "voice" or personality. The target register is plain scientific prose.

## Report

After the pass, list the changes grouped by pass (tic → fix, jargon → replacement, link
added), so the author can check each one.
