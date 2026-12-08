import pathlib
import sys
import unittest
from collections import Counter

sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "src"))
from details import TYPES, store
from hazard import hazards
from score import score


class Details(unittest.TestCase):
    def test_types_are_balanced_and_anchors_unique(self):
        rows = store(20, seed=1)
        self.assertEqual(Counter(r["type"] for r in rows), {t: 4 for t in TYPES})
        self.assertEqual(len({r["anchor"] for r in rows}), 20)

    def test_same_seed_gives_same_store(self):
        self.assertEqual(store(20, seed=7), store(20, seed=7))


class Scoring(unittest.TestCase):
    def test_original_text_is_intact(self):
        rows = store(50, seed=2)
        note = " ".join(r["text"] for r in rows)
        self.assertEqual({score(r, note) for r in rows}, {"intact"})

    def test_empty_note_is_absent(self):
        self.assertEqual({score(r, "") for r in store(20, seed=3)}, {"absent"})

    def test_dropped_negation_is_altered(self):
        detail = {"type": "negation", "anchor": "Barton", "payload": "not"}
        self.assertEqual(score(detail, "Barton is insured. Fenwick is not."), "altered")

    def test_changed_number_is_altered(self):
        detail = {"type": "number", "anchor": "Barton", "payload": "412 kg"}
        self.assertEqual(score(detail, "Barton weighs 421 kg."), "altered")


class Hazard(unittest.TestCase):
    def test_lost_details_leave_the_risk_set(self):
        table = hazards([[True, False, True], [True, True, False], [True, True, True]])
        self.assertEqual([(r["at_risk"], r["lost"]) for r in table], [(3, 1), (2, 1)])


if __name__ == "__main__":
    unittest.main()
