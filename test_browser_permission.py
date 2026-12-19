import os
import unittest
from unittest.mock import patch

from scraper.browser import SyncBrowserManager


class BrowserPermissionTests(unittest.TestCase):
    def test_browser_collection_requires_explicit_source_authorization(self):
        with patch.dict(os.environ, {}, clear=True):
            manager = SyncBrowserManager()
            with self.assertRaisesRegex(PermissionError, "permission"):
                manager.start()


if __name__ == "__main__":
    unittest.main()
