import unittest
from discover import resolve

class DiscoveryTests(unittest.TestCase):
    def test_supported(self):
        self.assertEqual(resolve('https://youtu.be/example')['provider'], 'youtube')
    def test_search(self):
        self.assertIn('a%26b', resolve('a&b')['links']['youtube'])
    def test_reject(self):
        for value in [None, '', '\nhttps://youtu.be/a', 'https://@youtu.be/a', 'https://youtu.be:444/a', 'https://youtu.be.evil.example/a', 'https://evil.example\\@youtu.be/a', 'http://youtu.be/a', 'https://youtu.be/a b', 'https://youtu.be/a\x7f']:
            with self.subTest(value=value), self.assertRaises(ValueError):
                resolve(value)
