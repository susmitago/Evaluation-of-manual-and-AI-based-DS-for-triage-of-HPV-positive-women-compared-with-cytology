"""Check Table 2 point estimates against the public counts in Table 1.

Source (CC0): https://doi.org/10.1371/journal.pmed.1005309
Run with python3 -m unittest -v test_table2.
"""

import unittest


# Table 1, last four rows. Columns are no biopsy, normal histology,
# CIN1/unclassified, CIN2, CIN3/AIS and cancer, respectively.
TOTALS = (1508, 570, 308, 186, 373, 14)
POSITIVES = {
    "Cytology (ASC-US or higher)": (172, 173, 172, 102, 269, 12),
    "Manual DS (1+)": (393, 231, 192, 150, 339, 14),
    "Automated DS (15 st.sd, 2+)": (423, 251, 181, 141, 339, 14),
}

# Table 2, first three rows. All values are percentages to one decimal.
METRICS = ("Positivity", "Sensitivity", "Specificity", "PPV", "cNPV")
PUBLISHED = {
    "Cytology (ASC-US or higher)": (30.4, 72.6, 75.9, 31.2, 5.1),
    "Manual DS (1+)": (44.6, 91.2, 62.4, 26.8, 2.1),
    "Automated DS (15 st.sd, 2+)": (45.6, 91.2, 61.3, 26.2, 2.1),
}


def estimates(positive):
    # Follow the primary analysis. The no-biopsy group is included in <CIN3.
    cases = sum(TOTALS[-2:])
    noncases = sum(TOTALS[:-2])
    tp = sum(positive[-2:])
    fp = sum(positive[:-2])
    fn = cases - tp
    tn = noncases - fp
    return (
        (tp + fp) / (cases + noncases),
        tp / cases,
        tn / noncases,
        tp / (tp + fp),
        fn / (tn + fn),  # cNPV is the complement of the negative predictive value.
    )


class Table2Tests(unittest.TestCase):
    def test_table1_margins(self):
        self.assertEqual(sum(TOTALS), 2959)
        self.assertEqual(sum(TOTALS[-2:]), 387)
        self.assertEqual(POSITIVES.keys(), PUBLISHED.keys())
        for method, counts in POSITIVES.items():
            with self.subTest(method=method):
                self.assertEqual(len(counts), len(TOTALS))
                for count, total in zip(counts, TOTALS):
                    self.assertGreaterEqual(count, 0)
                    self.assertLessEqual(count, total)

    def test_published_percentages(self):
        for method, expected in PUBLISHED.items():
            actual = estimates(POSITIVES[method])
            self.assertEqual(len(expected), len(METRICS))
            self.assertEqual(len(actual), len(METRICS))
            for name, value, reported in zip(METRICS, actual, expected):
                with self.subTest(method=method, metric=name):
                    self.assertEqual(round(100 * value, 1), reported)


if __name__ == "__main__":
    unittest.main()
