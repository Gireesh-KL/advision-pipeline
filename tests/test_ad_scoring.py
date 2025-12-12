import unittest
import ad_scoring

class TestAdScoring(unittest.TestCase):
    def test_basic_scoring(self):
        ad = {'clicks': 150, 'impressions': 2000, 'ctr': 1.0}
        s = ad_scoring.score(ad)
        # clicks >100 -> +10, impressions>1000 -> +5 => 15 * ctr 1.0 = 15
        self.assertEqual(s, 15)

    def test_no_ctr(self):
        ad = {'clicks': 50, 'impressions': 500}
        s = ad_scoring.score(ad)
        self.assertEqual(s, 0)

    def test_ctr_multiplier(self):
        ad = {'clicks': 150, 'impressions': 1500, 'ctr': 0.5}
        s = ad_scoring.score(ad)
        self.assertEqual(s, 7.5)

if __name__ == '__main__':
    unittest.main()
