"""Tests for letter_check.py. Run: python3 -m unittest test_letter_check (from tools/)."""
import tempfile
import unittest
from pathlib import Path

import letter_check

STRONG = r"""\documentclass{wisletter}
\candidate{Dana}{Levi}
\begin{document}
\opening{Dear Members of the Committee,}

I supervised \fname{} for two years on her MSc thesis, and she is the strongest of the 30 MSc students I have advised since 2015.

She proposed the evaluation protocol herself after our baseline failed; it is now used by two other groups. The resulting paper was accepted at NeurIPS 2025, where she is first author.

She is original and analytical, and she runs her own line of research.

\closing{Sincerely,}
\end{document}
"""

WEAK = r"""\documentclass{wisletter}
\begin{document}
\opening{Dear Committee,}

I have known him since 2024, when he took my course. He may become a good researcher with time.

He is hardworking, diligent and dedicated. He wrote two papers. He lacks experience in writing.

This paragraph describes the most important piece of work the candidate did.

\closing{Sincerely,}
\end{document}
"""


def run(text, **kw):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "main.tex"
        p.write_text(text, encoding="utf-8")
        return letter_check.check(p, **kw)


def entries(rep, level=None):
    return [f["entry"] for f in rep["findings"] if level is None or f["level"] == level]


class TestStrong(unittest.TestCase):
    def setUp(self):
        self.rep = run(STRONG)

    def test_no_residue_or_hedges(self):
        self.assertNotIn("Template residue and names", entries(self.rep))
        self.assertNotIn(letter_check.NO_HEDGES_ENTRY, entries(self.rep))

    def test_rank_has_pool_and_window(self):
        self.assertEqual(entries(self.rep, 1), [])

    def test_paper_with_venue_passes(self):
        self.assertNotIn("Describe the research, and translate its currency", entries(self.rep))

    def test_comments_and_preamble_ignored(self):
        self.assertNotIn("documentclass", self.rep["first_paragraph"])


class TestWeak(unittest.TestCase):
    def setUp(self):
        self.rep = run(WEAK, cap_words=20)

    def test_residue(self):
        self.assertIn("Template residue and names", entries(self.rep, letter_check.MECH))

    def test_cap(self):
        self.assertIn("Obey the call before anything else", entries(self.rep, 0))

    def test_hedge_in_first_paragraph(self):
        self.assertIn("The first paragraph carries the verdict", entries(self.rep, 1))

    def test_no_rank(self):
        self.assertIn("A rank is believed only when it is rationed and reproducible",
                      entries(self.rep, 1))

    def test_negative_and_hedge(self):
        whats = [f["what"] for f in self.rep["findings"] if f["level"] == 3]
        self.assertTrue(any("lacks" in w for w in whats))
        self.assertTrue(any("'may'" in w for w in whats))

    def test_paper_without_venue(self):
        self.assertIn("Describe the research, and translate its currency", entries(self.rep, 2))

    def test_effort_over_ability_is_advisory(self):
        whats = [f["what"] for f in self.rep["findings"]]
        self.assertTrue(any(w.startswith("advisory: effort words") for w in whats))


NAMED = r"""\candidate{Noa}{Cohen}
\begin{document}
I have advised \fname{} for a year, and she is the best student I have had in years.

Perhaps Noa will one day lead her own group. Noa is kind of quiet in meetings.

\end{document}
"""


class TestNames(unittest.TestCase):
    def setUp(self):
        self.rep = run(NAMED)

    def test_bare_name_counts_as_candidate(self):
        whats = [f["what"] for f in self.rep["findings"] if f["level"] == 3]
        self.assertTrue(any("'Perhaps'" in w for w in whats))

    def test_literal_name_beside_macro(self):
        whats = [f["what"] for f in self.rep["findings"] if f["level"] == letter_check.MECH]
        self.assertTrue(any("literal name 'Noa'" in w for w in whats))

    def test_bare_years_is_not_a_window(self):
        whats = [f["what"] for f in self.rep["findings"] if f["level"] == 1]
        self.assertTrue(any("time window" in w for w in whats))

    def test_kind_of_is_not_communal(self):
        self.assertEqual(self.rep["stats"]["communal"], 0)


class TestComments(unittest.TestCase):
    def test_percent_comment_stripped_but_escaped_kept(self):
        rep = run("\\begin{document}\nShe is in the top 5\\% of the 40 students I taught in 10 years. "
                  "% might weak\n\n\\end{document}\n")
        self.assertNotIn(letter_check.NO_HEDGES_ENTRY, entries(rep))



TWO_CALLS = r"""\documentclass{wisletter}
\candidate{Dana}{Levi}
\newif\ifnyu \nyufalse
\ifnyu
  \recipient{NYU Fellowship}
\else
  \recipient{Fulbright Fellowship}
\fi
\begin{document}
\opening{Dear Committee,}

I recommend \fname{} for the \recto{}. She is the strongest of the 30 MSc students I have advised since 2015.

\ifnyu
She is ready for an independent position at NYU and its data science community.
\else
She will carry her collaborations between Israel and the United States.
\fi

\closing{Sincerely,}
\end{document}
"""


class TestSwitches(unittest.TestCase):
    def test_default_branch(self):
        rep = run(TWO_CALLS)
        self.assertIn("Fulbright Fellowship", rep["first_paragraph"])
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "main.tex"
            f.write_text(TWO_CALLS, encoding="utf-8")
            body = " ".join(t for _, t in letter_check.read_body(f))
        self.assertIn("Israel", body)
        self.assertNotIn("NYU", body)

    def test_override(self):
        rep = run(TWO_CALLS, overrides={"nyu": True})
        self.assertIn("NYU Fellowship", rep["first_paragraph"])


class TestPlaceholders(unittest.TestCase):
    def test_ph_macro_is_residue(self):
        rep = run(STRONG.replace("She is original", r"\ph{a story} She is original"))
        self.assertIn("Template residue and names", entries(rep, letter_check.MECH))

    def test_one_of_the_five_most_is_a_rank(self):
        rep = run(STRONG.replace("she is the strongest of the 30 MSc students I have advised since 2015",
                                 "of the roughly 100 researchers I worked with over 10 years, she is one of the five most creative"))
        self.assertNotIn("no rank or comparative claim anywhere in the letter",
                         [f["what"] for f in rep["findings"]])


class TestGenresAndPrecision(unittest.TestCase):
    def test_verdict_phrase_satisfies_first_paragraph(self):
        doc = r"""\documentclass{wisletter}
\candidate{Dana}{Levi}
\begin{document}
\opening{Dear Committee,}

I strongly recommend \fname{} \lname{} for a faculty position.

She is the strongest of the 30 students I advised since 2015. She is original and independent.

\closing{Sincerely,}
\end{document}
"""
        rep = run(doc)
        self.assertNotIn("The first paragraph carries the verdict", entries(rep, 1))

    def test_collaboration_flags_praise_and_skips_rank(self):
        doc = r"""\documentclass{wisletter}
\begin{document}
\opening{Dear Committee,}

I am delighted to recommend Dr. Smith, an exceptional researcher, and intend to collaborate on this NSF project.

\closing{Sincerely,}
\end{document}
"""
        rep = run(doc, genre="collaboration")
        self.assertIn("Know which genre you are writing", entries(rep, 0))
        self.assertEqual(entries(rep, 1), [])

    def test_support_skips_rank_and_bias(self):
        doc = r"""\documentclass{wisletter}
\begin{document}
\opening{Dear Committee,}

I am happy to support the Emmy Noether project and will share our evaluation benchmarks and host a student visit.

\closing{Sincerely,}
\end{document}
"""
        rep = run(doc, genre="support")
        self.assertEqual(entries(rep, 1), [])

    def test_institution_rank_not_flagged_as_candidate_rank(self):
        doc = STRONG.replace(
            "She is original",
            "She moved to one of the top institutions in her field. She is original",
        )
        rep = run(doc)
        self.assertEqual(entries(rep, 1), [])

    def test_positive_criticism_and_others_lack_not_flagged(self):
        doc = STRONG.replace(
            "She is original",
            "She takes criticism seriously, a maturity which many senior researchers lack. "
            "She supported teammates through personal difficulties with professionalism. She is original",
        )
        rep = run(doc)
        self.assertNotIn(letter_check.NO_HEDGES_ENTRY, entries(rep, 3))

    def test_health_detail_flagged_advisory(self):
        doc = STRONG.replace("She is original", "After recovering from depression in 2024, she is original")
        rep = run(doc)
        whats = [f["what"] for f in rep["findings"] if f["level"] == 1]
        self.assertTrue(any("medical/health detail" in w for w in whats))

    def test_nested_textbf_unwrapped_and_under_peer_review_accepted(self):
        doc = STRONG.replace(
            "The resulting paper was accepted at NeurIPS 2025, where she is first author.",
            r"\textbf{\fname{} led three papers}, all now under peer review. The third paper shows her maturity.",
        )
        rep = run(doc)
        self.assertNotIn("Describe the research, and translate its currency", entries(rep, 2))
        self.assertNotIn(r"\textbf", rep["first_paragraph"])

    def test_parenthetical_nickname_not_flagged_as_literal_name(self):
        doc = r"""\documentclass{wisletter}
\candidate{Sam}{Cohen}
\begin{document}
\opening{Dear Committee,}

I strongly recommend Samuel (Sam) Cohen. \fname{} is the strongest of 30 students since 2015 and is original.

\closing{Sincerely,}
\end{document}
"""
        rep = run(doc)
        self.assertNotIn("Template residue and names", entries(rep, letter_check.MECH))

    def test_inline_switch_and_newcommand_recto_expand(self):
        doc = r"""\documentclass{wisletter}
\candidate{Dana}{Levi}
\newcommand{\recto}{Google PhD Fellowship}
\newif\ifms \msfalse
\newcommand{\target}{\ifms the MS program\else doctoral study\fi}
\begin{document}
\opening{Dear Committee,}

I strongly recommend \fname{} for \target{} and the \recto{}. She is the strongest of 30 students since 2015 and is original.

\closing{Sincerely,}
\end{document}
"""
        rep_phd = run(doc)
        self.assertIn("doctoral study", rep_phd["first_paragraph"])
        self.assertIn("Google PhD Fellowship", rep_phd["first_paragraph"])
        self.assertNotIn("\\ifms", rep_phd["first_paragraph"])
        rep_ms = run(doc, overrides={"ms": True})
        self.assertIn("the MS program", rep_ms["first_paragraph"])

    def test_stale_preamble_name_and_opening_footnote_flagged(self):
        doc = r"""\documentclass{csail-letter}
\newcommand{\fname}{Maya}
\newcommand{\lname}{Patel}
\begin{document}
\opening{Dear Committee,}

I strongly recommend Dana Levi for the fellowship.\footnote{About me.} She has worked with me for two years on two large projects that resulted in strong empirical and theoretical advances, and she is the strongest of the 30 students I have supervised since 2015. She is original and independent, and she designed the full evaluation protocol on her own.

\closing{Sincerely,}
\end{document}
"""
        rep = run(doc)
        mech_whats = [f["what"] for f in rep["findings"] if f["level"] == letter_check.MECH]
        self.assertTrue(any("stale copied template" in w for w in mech_whats))
        l1_entries = entries(rep, 1)
        self.assertIn("Your credentials calibrate, they do not impress", l1_entries)

    def test_grad_students_lack_and_among_the_rare_not_flagged(self):
        doc = STRONG.replace(
            "She is original",
            "She is among the rare scholars tackling this problem, showing maturity that grad students often lack. She is original",
        )
        rep = run(doc)
        self.assertEqual(entries(rep, 1), [])
        self.assertNotIn(letter_check.NO_HEDGES_ENTRY, entries(rep, 3))

    def test_named_peer_comparison_needs_no_pool_size(self):
        doc = STRONG.replace(
            "She is original",
            "Her mentoring is stronger than those of Jane Roe and John Doe when they applied. She is original",
        )
        rep = run(doc)
        self.assertEqual(entries(rep, 1), [])


if __name__ == "__main__":
    unittest.main()
