I want a second, independent opinion on an editing skill I use with Claude. Please use it,
test it, criticize it and improve it. You did not write it, so don't be polite about it.

## What it is

`SKILL.md` (attached, or `skills/deslop/SKILL.md` in github.com/borgr/paper-sharpener) is a
set of passes for editing scientific and grant prose. It removes sentences and tics that make text read as machine-drafted
and hollow, without changing my claims or my voice. Pass 0 checks content (sentences that say
nothing new, say it twice, use a metaphor in place of a mechanism, claim "every" without a count,
name a placeholder instead of a choice ("selected layers"), promise nothing that could fail, or paragraphs that read as a checklist).
Passes 1–4 work on wording, jargon, flow (Gopen & Swan) and length.

Pass 0 grew out of this sentence, which sounded machine-made to me beyond its colon:
"The real clinics measure progress: a gain counts only when it appears on patients the model
has never seen, confirmed in the real ward."
(The original came from an unpublished grant draft. This is a constructed stand-in with the
same shape.)
Its rules went through four critique rounds by Claude subagents, two blind tests and one
Gemini review. Most reviewers were the same model as the one that drafts my text, so a
different model may see blind spots they share. That is the main reason I am asking you.

## Material (in `eval/` next to the skill)

- `human/*.txt`: intro paragraphs from four papers written before 2023 (no LLM). Treat them
  as good prose. A rule that flags them often is noisy.
- `ai_raw.txt`: eight unedited model-written grant paragraphs.
- `ai_example_para.txt`: the paragraph that contains the sentence above.
- `heldout/blind.txt`: 20 shuffled paragraphs (12 human papers, 8 model drafts). The labels
  are in `heldout/blind_key.json`. **Do not open the key until you have made your own
  judgements.** The `apply_*.jsonl` files are earlier Claude annotators' flags. Look at them only after your own run, to compare.
- `rules_v0.md`: the first draft of Pass 0, before the audit, for contrast.

Results so far are in `eval/README.md`. Two Claude annotators and one Gemini review agree that
Pass 0 flags model paragraphs about five times as often as human ones, and that rule G
(checklist paragraph) never fired on human text. Every annotator still guessed authorship
correctly on 20 of 20 paragraphs, so something that gives model text away is still outside the
rules.

## What to do

1. **Use it.** Run the full skill, as written, on `ai_example_para.txt` and on two paragraphs
   of `ai_raw.txt`. Produce the edited text and the Report it asks for. Note every place
   where an instruction was unclear, two instructions conflicted, or following a rule
   literally made a sentence worse.
2. **Blind test.** Apply Pass 0 and Pass 1 to `heldout/blind.txt`. For each paragraph, list
   your flags and guess human or model. Then open the key and report:
   - flags per paragraph on human vs model text, per rule;
   - which flags on human text were real weaknesses and which were false positives;
   - which model paragraphs you identified as model-written but the rules did not flag, and
     what gave them away.
3. **Criticize.** For each rule and each older tip, say whether it is general (useful on prose
   other than mine), whether a model can apply it consistently, and its typical false
   positives and false negatives. Be specific: quote the sentence and the rule wording that
   caused the error.
4. **Add.** Propose new rules only for failures you actually saw in steps 1–2. Rule G
   ("checklist paragraph": every expected item gets one sentence at the same weight, and
   nothing marks the hard part) is the newest and least tested. Check whether it flags good
   human prose, for example a methods section. Known gaps nobody has addressed yet are
   uniform sentence length and uniformly correct grammar. Any new rule needs the same form as
   Pass 0: pattern, test, a reader line saying what the reader experiences, fix, and what to
   keep.
5. **Check the skill against itself.** Does `SKILL.md` contain tics it forbids? Is anything
   redundant, stale or too long for a document read on every run?

## Constraints

- Keep my house rules. Minimal edits in my voice. No colon lead-ins, semicolon chains, em
  dashes, "where" relative clauses or "what" used as a noun. Never invent facts: a fix that
  needs a number, protocol or baseline becomes a question to the author.
- Don't edit `SKILL.md` itself. Write your proposed version as `SKILL.proposed.md` next to it
  (or return it in full if you have no file access), and a short `REVIEW.md` with your
  numbers, the strongest five criticisms ranked by impact, and each proposed change with the
  evidence for it.
- If you think a rule should be dropped, say so and show the evidence.
