# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
"""Moved to ``cnequity.ops.keys``; this name stays importable."""

import sys

from cnequity.ops import keys as _moved

sys.modules[__name__] = _moved
