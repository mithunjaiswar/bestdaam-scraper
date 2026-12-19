import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import cloud_update


class CloudUpdatePermissionTests(unittest.TestCase):
    def test_unapproved_flipkart_source_skips_browser_pipeline(self):
        with tempfile.TemporaryDirectory() as directory:
            catalog = Path(directory) / "data" / "products.json"
            catalog.parent.mkdir()
            catalog.write_text(json.dumps([]), encoding="utf-8")
            with (
                patch.dict(os.environ, {}, clear=True),
                patch("sys.argv", ["cloud_update.py", "--site-dir", directory]),
                patch("cloud_update.run") as run,
            ):
                cloud_update.main()

        self.assertEqual(run.call_count, 1)
        self.assertEqual(run.call_args.args[1], "refresh_amazon_creators.py")


if __name__ == "__main__":
    unittest.main()
