"""Recheck the theorem signatures, then require a proof failure in each
altered declaration. These are sensitivity tests, not disproofs of the edits."""
from pathlib import Path
import re
import subprocess as sp
from tempfile import TemporaryDirectory

formal = Path(__file__).resolve().parents[1] / "formal"
header = """import OrTheorem

set_option autoImplicit false
open Finset
noncomputable section
namespace Sauer.Exchanges.Triples
variable {α : Type*} [DecidableEq α]
variable {M F S C : Family α} {T U V P Q : Finset α} {k r : ℕ}
"""
cases = [
    ("avoidance in exchange", "OrExchange", "exchange", "Two M F T U", "Many M F U"),
    ("target outside packing", "OrExchange", "exchange", "nt : T ∉ M", "nt : T ∈ M"),
    ("zero charge for poor rows", "OrTheorem", "two_replacements", "+ (poor M F).card", "+ 0"),
    ("strict covering inequality", "OrTheorem", "two_replacements", "C.card ≤", "C.card <"),
    ("wrong size of faces", "OrTheorem", "two_replacements", "Uniform r C", "Uniform (r+1) C"),
    ("weaker rank input", "OrTheorem", "two_replacements", "2 ≤ r", "1 ≤ r"),
    ("one owner instead of all", "OrTheorem", "no_poor", "∀ U ∈ M, Many", "∃ U ∈ M, Many"),
    ("misaligned budget", "OrTheorem", "compensated", "budget : WithinBudget M F r", "budget : WithinBudget M F (r+1)"),
    ("strict extremal inequality", "OrTheorem", "erdos_719_replacements", "D.card ≤", "D.card <"),
    ("wrong edge size", "OrTheorem", "erdos_719_replacements", "H.IsUniform r", "H.IsUniform (r+1)"),
    ("remove budget test", "OrTheorem", "erdos_719_replacements", "WithinBudget M (simplices H r) r", "True"),
    ("maximality for a different simplex family", "OrTheorem", "erdos_719_replacements", "MaximalSize (simplices H r) M", "MaximalSize (simplices H (r+1)) M"),
]


def run(path, change):
    text = header
    regions = []
    for i, (label, module, name, old, new) in enumerate(cases):
        source = (formal / (module + ".lean")).read_text()
        block = source.split("theorem " + name + " ", 1)[1].split("\n\n", 1)[0]
        if block.count(old) != 1:
            raise ValueError(f"{label} changed upstream")
        body = block.replace(old, new) if change else block
        text += f"\ntheorem control_{i} " + body + "\n"
        last = text.count("\n")
        start = last - body.split(":= by\n", 1)[1].count("\n") - 1
        anchor = text.splitlines()[start - 1].rindex("by")
        regions.append((label, (start, anchor), (last + 1, 0)))
    path.write_text(text + "\nend Sauer.Exchanges.Triples\n")
    cmd = ["lake", "env", "lean", "-j1", str(path.relative_to(formal))]
    result = sp.run(cmd, cwd=formal, text=True, capture_output=True)
    log = result.stdout + result.stderr
    if not change:
        if result.returncode:
            raise RuntimeError(log)
        print(f"Accepted {len(regions)} unchanged copies.", flush=True)
        return
    if result.returncode != 1 or any(term in log.lower() for term in
            ["unknown module", "unknown identifier", "unexpected token", "unexpected end",
             "invalid field", "maximum recursion", "maximum number of heartbeats", "out of memory"]):
        raise RuntimeError(log)
    errors = [(int(x), int(y)) for x, y in re.findall(r"Negative.lean:(\d+):(\d+): error", log)]
    for label, first, last in regions:
        if not any(first <= x < last for x in errors):
            raise RuntimeError(f"No proof error for {label}.\n{log}")
        print(f"Rejected edit to {label} as expected.", flush=True)
    if any(not any(first <= x < last for _, first, last in regions) for x in errors):
        raise RuntimeError(log)


with TemporaryDirectory(dir=formal) as folder:
    file = Path(folder) / "Negative.lean"
    run(file, False)
    run(file, True)
