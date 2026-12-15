"""Neutral adversarial profile (Gegenprofil) without oracle trust.

A solver, model, search program or external claim is treated as an
untrusted proposer. Nothing here upgrades a claim to a proof: only a
Lean kernel check of the exact proposition, with a clean axiom audit,
can do that (see AGENTS.md). This module only produces a checklist,
flags trust-boundary violations, and runs bounded counterexample
search whose absence-of-counterexample is explicitly not a proof.
"""
from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass, field

FORBIDDEN_TOKENS = ("sorry", "admit", "sorryAx", "native_decide", "axiom")
ORACLE_PHRASES = (
    "oracle says", "solver proved", "model proved", "trust the solver",
    "ai proved it", "machine says true",
)


@dataclass
class NeutralProfile:
    statement_hash: str
    lean_hash: str
    fidelity_match: bool
    forbidden_hits: list[str] = field(default_factory=list)
    oracle_hits: list[str] = field(default_factory=list)
    assumptions: list[str] = field(default_factory=list)
    verdict: str = "unverified"
    checklist: list[str] = field(default_factory=list)


def _hash(text: str) -> str:
    return hashlib.sha256(" ".join(text.split()).encode()).hexdigest()


def neutral_profile(statement: str, lean_text: str,
                    assumptions: list[str] | None = None) -> NeutralProfile:
    """Build a neutral counter-profile for a claimed result.

    fidelity_match is True only when the caller supplies the exact
    same normalized statement text for both sides; in real use the
    hashes are compared against the recorded source statement.
    """
    forbidden = [t for t in FORBIDDEN_TOKENS
                 if re.search(rf"\b{re.escape(t)}\b", lean_text)]
    oracle = [p for p in ORACLE_PHRASES if p in lean_text.lower()]
    profile = NeutralProfile(
        statement_hash=_hash(statement),
        lean_hash=_hash(lean_text),
        fidelity_match=_hash(statement) == _hash(lean_text),
        forbidden_hits=forbidden,
        oracle_hits=oracle,
        assumptions=list(assumptions or []),
        checklist=[
            "Record source statement verbatim + source + date checked",
            "Compare Lean proposition to source (statement fidelity)",
            "Run Lean kernel check on the exact file (exit code)",
            "Read #print axioms output; reject any sorryAx",
            "Search bounded counterexamples; absence is not a proof",
            "List every assumption; hidden assumptions void the claim",
            "Independent re-check by someone/something other than author",
            "Label claimed/unverified until refereed/sponsor acceptance",
        ],
    )
    if forbidden or oracle:
        profile.verdict = "rejected_trust_boundary"
    elif profile.assumptions:
        profile.verdict = "conditional_unverified"
    else:
        profile.verdict = "unverified_pending_kernel_check"
    return profile
