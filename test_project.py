import unittest

import main as urls


class ProjectTests(unittest.TestCase):
    def test_10_url(self):
        self.assertFalse(urls.inspect("https://example.com/")["indicators"])
        self.assertEqual(urls.inspect("https://example.com@other.example/")["host"], "other.example")
        self.assertTrue(urls.inspect("http://[::1]/")["indicators"])
        with self.assertRaises(ValueError):
            urls.inspect("https://bad.example:99999")
