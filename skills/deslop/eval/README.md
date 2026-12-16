# deslop evaluation material

## Files

- `human/` Introduction paragraphs from four papers written before 2023, extracted from ar5iv,
  used to tune Pass 0 against false positives. Short excerpts for evaluation, copyright with
  their authors.
  - Lipton & Steinhardt, "Troubling Trends in Machine Learning Scholarship", arXiv:1807.03341
  - Kaplan et al., "Scaling Laws for Neural Language Models", arXiv:2001.08361
  - Choshen et al., "Fusing finetuned models for better pretraining", arXiv:2204.03044
  - Vaswani et al., "Attention Is All You Need", arXiv:1706.03762
- `ai_raw.txt` Eight unedited model-written grant paragraphs on varied topics.
- `ai_example_para.txt` A constructed paragraph with the shape of the model draft that started
  Pass 0 (the original is from an unpublished grant).
- `heldout/blind.txt` 20 shuffled paragraphs never used for tuning. 12 are human, from
  He et al., "Deep Residual Learning" (arXiv:1512.03385), Devlin et al., "BERT"
  (arXiv:1810.04805), Kingma & Welling, "Auto-Encoding Variational Bayes" (arXiv:1312.6114)
  and Choshen et al., "The Grammar-Learning Trajectories of Neural Language Models"
  (arXiv:2109.06096). 8 come from `ai_raw.txt`. Labels are in `blind_key.json`. `score.py`
  compares two annotation files against the key (edit the two file names inside it).
- `heldout/apply_1.jsonl`, `apply_2.jsonl` Two Claude annotators, Pass 0 rules A–F of the
  first audited version.
- `heldout/apply_v5_*.jsonl` Two Claude annotators, the version that added rule G and Pass 1.
- `rules_v0.md`, `SKILL_before_audit.md` The skill before the audit, for contrast.

## Results (Pass 0 flags per paragraph on the blind set)

| Version and annotator | Human | Model | Model paragraphs flagged | Authorship guesses |
|---|---|---|---|---|
| Rules A–F, two Claude annotators | 0.33–0.58 | 1.1–1.25 | 5–6 of 8 | 20 of 20 |
| With rule G, two Claude annotators | 0.25–0.33 | 1.5–1.6 | 7–8 of 8 | 20 of 20 |
| Same, Gemini (independent review) | 0.42 | 2.38 | 8 of 8 | 20 of 20 |

Rule G (checklist paragraph) did not fire on human text in any of the three runs. Rule B had no
false positives on human text in any run. Pass 1 punctuation fires on human papers too, because
it enforces a house style and does not indicate a model. Every annotator guessed authorship
correctly on all 20 paragraphs, so the skill does not capture every cue that gives a model
draft away. The Gemini review led to the current rule E (placeholder specifics), the
claim-strength guard and the self-audit in Pass 4.
