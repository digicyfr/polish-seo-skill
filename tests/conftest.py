"""Keeps the suite independent of the developer's own seo-pl profile.

Removed before pytest imports any test module: a rejected value would
otherwise stop the import of google_auth and abort collection, and the
installer tests in test_matomo_report.py expect the default directory.
"""

import os

os.environ.pop("SEO_PL_PROFILE_DIR", None)
