"""HCSMath research engine core (foundation).

Honesty contract: only Lean kernel-checked statements (with no extra
axioms beyond the standard Lean ones) count as formally verified.
Bounded numerics, fidelity checks and textual audits never do.
"""
from .ast_nodes import (And, BinOp, Divides, Eq, Exists, ForAll, Implies,
                        IntLit, Le, Lt, NatLit, Not, Or, Powerful, Prime, Sum, Var,
                        canonical_string, from_dict, from_json,
                        proposition_hash, to_dict, to_json)
from .translator import (parse_latex, parse_lean, parse_natural_language,
                         to_latex, to_lean, to_natural_language)
from .fidelity import FidelityReport, check_fidelity
from .audit import (AuditReport, audit_lean_file, audit_lean_source,
                    print_axioms_template, trust_boundary_report)
from .counterexample import CounterexampleResult, evaluate, search_counterexample
from .experiments import ExperimentResult, manifest, run_experiment
from .db import Status, TheoremDB, TheoremRecord
from .agents import STAGES, LoopRunner, Role, Task, TaskQueue, TaskStatus
from .api import TOOLS, handle_request

__version__ = "0.1.0-foundation"
__all__ = [n for n in dir() if not n.startswith("_")]
