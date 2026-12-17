import importlib
import pkgutil
from collections.abc import Callable
from pathlib import Path

from chxtools.workflow._registry import snapshot


def eager_import(package_name: str) -> None:
    """
    Import *every* module under ``package_name`` (recursively).

    This forces all @workflow decorators to run, populating the registry.
    """
    pkg = importlib.import_module(package_name)
    pkg_path = Path(pkg.__file__).parent

    for _, mod_name, is_pkg in pkgutil.iter_modules([str(pkg_path)]):
        full_name = f"{package_name}.{mod_name}"
        importlib.import_module(full_name)
        if is_pkg:
            eager_import(full_name)

def collect_workflows() -> dict[str, Callable]:
    """Return a snapshot of all registered workflows."""
    return snapshot()

def discover_workflows(package_name: str) -> dict[str, Callable]:
    """
    Convenience for automation:
    eagerly import the package tree,
    return the workflow dictionary.
    """
    eager_import(package_name)
    return collect_workflows()