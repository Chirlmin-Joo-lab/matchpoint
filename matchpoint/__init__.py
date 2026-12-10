from matchpoint.core import MatchPoint
from pathlib import Path


def get_version():
    import subprocess, datetime

    repo_root = Path(__file__).parent.parent

    __tag__ = subprocess.check_output(
        ["git", "-C", str(repo_root), "describe", "--tags", "--abbrev=0"],
        text=True,
    ).strip()[1:]

    __commit__ = subprocess.check_output(
        ["git", "-C", str(repo_root), "rev-parse", "HEAD"],
        text=True
    ).strip()[:9]

    __date__ = datetime.datetime.now().strftime("%Y%m%d")

    return __tag__ + "+g" + __commit__ + ".d" + __date__

try:
    from ._version import version as __version__
except ImportError:
    try:
        __version__ = get_version()
    except (LookupError, ImportError):
        __version__ = '0.0.0'