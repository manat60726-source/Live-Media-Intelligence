import unittest
from lmi import select_frame

class SamplingTests(unittest.TestCase):
    def test_periodic(self):
        self.assertTrue(select_frame(1.0, 0))
    def test_motion(self):
        self.assertTrue(select_frame(0.2, 0.5))
    def test_rate_limit(self):
        self.assertFalse(select_frame(0.05, 0.9))
    def test_quiet(self):
        self.assertFalse(select_frame(0.2, 0.01))

if __name__ == "__main__":
    unittest.main()
