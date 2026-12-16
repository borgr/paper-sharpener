# Candidate rules v0 (beyond word-level tics)

Motivating sentence (grant paragraph, AI-drafted):
"The real clinics measure progress: a gain counts only when it appears on patients the model
has never seen, confirmed in the real ward." (constructed stand-in for a sentence from an
unpublished grant draft)

## R1. Slogan then gloss
Pattern: a short abstract clause (a "headline") followed, after a colon, dash or full stop, by
a clause that restates it with content. The claim arrives twice.
Test: delete the headline half. If nothing is lost but rhythm, it was a slogan.
Fix: keep the content half.

## R2. Default practice presented as a decision
Pattern: a sentence asserts a practice every reviewer in the field assumes (held-out test
data, baselines, several seeds, ablations, human evaluation) in the tone of a principle
("counts only when", "we ensure", "rigorously").
Test: would a field reviewer assume this if the sentence were missing?
Fix: cut it, or replace it with the part that is not default (numbers, protocol, what is
unusual).

## R3. Portable sentence
Pattern: the sentence could be pasted into another proposal unchanged. No number, named
object, method or condition specific to this project.
Test: name one concrete item only this project has.
Fix: add the specific or cut.

## R4. Parallel enumeration with a cadence closer
Pattern: consecutive sentences share one skeleton ("X teaches..., Y becomes..., Z
measures..."), each mapping an item to a role, and the last is shorter or aphoristic, often
ending in a trailing echo phrase.
Test: are the items really the same kind of thing, and does the form hide relations among
them (order, dependency)? Does the last sentence add a fact or a cadence?
Fix: say how the items relate; end on the last concrete fact.

## R5. Inanimate agents
Pattern: an abstract or inanimate subject takes a verb that needs an agent (teach, measure,
judge, decide, count, drive, reveal).
Test: who actually does it, and how? If the verb hides a procedure the reader needs, name the
actor and the procedure.
Fix: "We evaluate each checkpoint on N unseen patients in the ward."

## R6. Contrast words with no stated contrast
"real", "true", "genuine", "actual" used where the contrasted thing is only implied
(e.g. "real clinics" vs the simulator never named in that sentence).
Fix: name the contrast once, or drop the word.
