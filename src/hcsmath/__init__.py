"""HCSMath research engine. Public exports are loaded on first access."""
from importlib import import_module

_EXPORTS = {
    "ast_nodes": ("And", "BinOp", "Divides", "Eq", "Exists", "ForAll", "Implies",
                  "IntLit", "Le", "Lt", "NatLit", "Not", "Or", "Powerful",
                  "Prime", "Sum", "Var", "canonical_string", "from_dict",
                  "from_json", "proposition_hash", "to_dict", "to_json"),
    "translator": ("parse_latex", "parse_lean", "parse_natural_language",
                   "to_latex", "to_lean", "to_natural_language"),
    "fidelity": ("FidelityReport", "check_fidelity"),
    "audit": ("AuditReport", "audit_lean_file", "audit_lean_source",
              "print_axioms_template", "trust_boundary_report"),
    "counterexample": ("CounterexampleResult", "evaluate", "search_counterexample"),
    "experiments": ("ExperimentResult", "manifest", "run_experiment"),
    "db": ("Status", "TheoremDB", "TheoremRecord"),
    "agents": ("STAGES", "LoopRunner", "Role", "Task", "TaskQueue", "TaskStatus"),
    "api": ("TOOLS", "handle_request"),
}
_MODULES = frozenset((*_EXPORTS, "kernel", "transport", "ui"))
_NAMES = {name: module for module, names in _EXPORTS.items() for name in names}
__all__ = sorted((*_NAMES, *_MODULES))


def __getattr__(name: str):
    if name == "__version__":
        from importlib.metadata import PackageNotFoundError, version
        try:
            value = version("hcsmath")
        except PackageNotFoundError:
            value = "unknown"
        globals()[name] = value
        return value
    module = _NAMES.get(name, name if name in _MODULES else None)
    if module is None:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
    loaded = import_module("." + module, __name__)
    value = getattr(loaded, name) if name in _NAMES else loaded
    globals()[name] = value
    return value
