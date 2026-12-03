import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import ifrs_agents


def test_version():
    assert ifrs_agents.__version__ == "0.1.0"
