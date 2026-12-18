# Verification guide

Run `python3 -B checks/verify.py` from the repository root. The command checks the exact output against [counts.txt](counts.txt) and reruns the negative controls with different hash seeds. Python 3.10 or later suffices. No dependency installation, downloaded data or network access is required.

- [construct.py](construct.py) implements the proof of Lemma 3. Call `select(rows)` with a list of pairs. Pair i consists of two ordered triples beginning with i, indexed from zero. The result gives one option index per pair. Owner symbols are shared between the slots. Give any other interior and exterior symbols distinct names.
- [choices.py](choices.py) fixes the first menu by symmetry, iterates over the 24 possibilities for each of the other four owners and decodes each selected option into a set. It checks contacts directly by intersection. The counts for cores count connected components, not menus. Additional tests use external symbols or many disconnected components.
- [geometry.py](geometry.py) directly compares set intersections with the transposition rule. Its cover algorithm takes an assumed maximum packing and checks the output by direct inclusion. The driver exhausts the families on k + 2 points for k equal to 3 and 4, with one packing per size up to relabelling. It excludes any family admitting a larger packing. The additional odd-rank tests use the complete family on k + 2 points, whose packing number follows from complementary pairs, or a family split into touching groups with one owner each. The program counts how often it uses each payment rule.
- [controls.py](controls.py) checks the obstruction in Section 9 directly on sets, including all sixteen selections, four lifts, eleven corrupted tables and seven malformed menu inputs.
- [verify.py](verify.py) runs these checks and compares the output to the archived record. The workflow also checks the file manifest.

The checks test the constructions in the article. The general theorems use the proofs in Sections 2–8.
