"""Run with python -m unittest discover -s tests from the project folder."""

import unittest
import pandas as pd

from task1 import SOURCE, CONTENT, clean_catalogue


class CleaningTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = pd.read_csv(SOURCE, dtype="string", keep_default_na=False)
        cls.clean, cls.removed, cls.fixes = clean_catalogue(cls.data)

    def test_row_totals(self):
        self.assertEqual(self.data.shape, (8790, 10))
        self.assertEqual(self.clean.shape, (8786, 10))
        self.assertEqual(len(self.data), len(self.clean) + len(self.removed))
        self.assertFalse(self.clean.duplicated(subset=CONTENT).any())
        self.assertTrue(self.clean.show_id.is_unique)
        self.assertEqual(self.clean.type.value_counts().to_dict(), {"Movie": 6123, "TV Show": 2663})

    def test_duplicate_log(self):
        expected = {"s5965": "s3997", "s5966": "s4523", "s5967": "s3963", "s6530": "s3372"}
        self.assertEqual(dict(zip(self.removed.removed_show_id, self.removed.kept_show_id)), expected)
        self.assertEqual(self.fixes, 14)
        self.assertEqual(int(self.data.duplicated().sum()), 0)
        self.assertEqual(set(self.data.show_id) - set(self.clean.show_id), set(expected))

    def test_missing_labels_and_valid_title(self):
        self.assertEqual(self.clean.director.eq("Unknown").sum(), 2587)
        self.assertEqual(self.clean.country.eq("Unknown").sum(), 287)
        self.assertFalse(self.clean.isna().any().any())
        self.assertEqual(self.clean.loc[self.clean.show_id.eq("s1468"), "title"].item(), "Unknown")
        self.assertEqual(self.clean.loc[self.clean.show_id.eq("s1"), "date_added"].item(), "2021-09-25")

    def test_different_show_with_same_title_is_kept(self):
        sample = self.data.head(2).copy()
        sample.loc[1, "title"] = sample.loc[0, "title"]
        clean, log, _ = clean_catalogue(sample)
        self.assertEqual(len(clean), 2)
        self.assertTrue(log.empty)

    def test_spaces_missing_values_and_case(self):
        sample = self.data.head(1).copy()
        sample.loc[0, ["director", "country", "rating", "type"]] = [" ", "  inDIA", "tv-ma", "tv  SHOW"]
        clean, _, _ = clean_catalogue(sample)
        self.assertEqual(clean.loc[0, "director"], "Unknown")
        self.assertEqual(clean.loc[0, "country"], "India")
        self.assertEqual(clean.loc[0, "rating"], "TV-MA")
        self.assertEqual(clean.loc[0, "type"], "TV Show")

    def test_conflicting_id_stops_the_run(self):
        sample = self.data.head(2).copy()
        sample.loc[1, "show_id"] = sample.loc[0, "show_id"]
        with self.assertRaises(ValueError):
            clean_catalogue(sample)

    def test_invalid_date_stops_the_run(self):
        sample = self.data.head(1).copy()
        sample.loc[0, "date_added"] = "2/31/2020"
        with self.assertRaises(ValueError):
            clean_catalogue(sample)


if __name__ == "__main__":
    unittest.main()
