"""Amplifier Python Development Bundle.

Provides comprehensive Python development tools including:
- Code quality checks (ruff format, ruff lint, pyright)
- Stub/placeholder detection
- Integration with Amplifier as tool and hook modules
"""

from .checker import PythonChecker
from .checker import check_content
from .checker import check_files
from .models import CheckConfig
from .models import CheckResult
from .models import Issue
from .models import Severity

__version__ = "0.3.2"

__all__ = [
    "PythonChecker",
    "check_files",
    "check_content",
    "CheckResult",
    "Issue",
    "Severity",
    "CheckConfig",
]
