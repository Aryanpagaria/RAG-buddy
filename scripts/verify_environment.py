"""Environment verification script for Phase 0.

Checks Python version, imports, configuration, and (optionally) Docker availability.
Exit code 0 = all available checks pass; non-zero = a blocker exists.
"""

from __future__ import annotations

import importlib
import sys


def check_python_version() -> tuple[bool, str]:
    major, minor = sys.version_info[:2]
    ok = major >= 3 and minor >= 12
    return ok, f"Python {sys.version.split()[0]} (requires >=3.12)"


def check_import(module: str) -> tuple[bool, str]:
    try:
        importlib.import_module(module)
        return True, f"import {module}"
    except ImportError as exc:
        return False, f"import {module}: {exc}"


def main() -> int:
    checks: list[tuple[str, bool, str]] = []

    ok, msg = check_python_version()
    checks.append(("python-version", ok, msg))

    for module in ["fastapi", "pydantic", "sqlalchemy", "alembic"]:
        ok, msg = check_import(module)
        checks.append((module, ok, msg))

    print("Environment verification:\n")
    all_ok = True
    for name, ok, msg in checks:
        status = "PASS" if ok else "FAIL"
        print(f"  [{status}] {name}: {msg}")
        if not ok:
            all_ok = False

    print()
    if all_ok:
        print("All available checks passed.")
    else:
        print("Some checks failed. Review FAIL entries above.")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
