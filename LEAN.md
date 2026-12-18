# Two private replacements in Lean 4

[Paper](paper.pdf) · [Main results](formal/OrTheorem.lean) · [Workflow](https://github.com/Javilop/erdos-719-two-replacements/actions/workflows/verify.yml)

## Scope

The formal result applies to **any finite family of distinct sets of size k ≥ 3 and every maximum packing**. Lean uses `r = k − 1`. The point type may be infinite. The central result `Sauer.Exchanges.Triples.two_replacements` constructs a cover by at most `r * M.card + (poor M F).card` faces. A poor row has fewer than two distinct private replacements. The definitions of [touching, privacy and maximum packing](formal/Packing.lean) quantify over actual sets, as do the [replacement counts](formal/OrKeep.lean) and [costs](formal/OrRates.lean).

| Part | Formal reference |
| --- | --- |
| Simultaneous selection and augmentation in Lemma 2 | [simultaneous and exchange](formal/OrExchange.lean) |
| Theorem 1 for arbitrary p and its case p = 0 | [two_replacements and no_poor](formal/OrTheorem.lean) |
| Costs in Section 8, including savings | [Policy.estimate](formal/OrTotal.lean), [policy_exists](formal/OrPolicy.lean), [payer_count](formal/OrRebate.lean) |
| No donors in even set size | [Policy.no_donors](formal/OrEven.lean) |
| Sufficient condition in Section 8 for Erdős–Sauer | [compensated and erdos_719_replacements](formal/OrTheorem.lean) |

The last theorem adds one hypothesis to the statement of #719. Its simplex family must have a maximum packing with two private replacements per row or with enough savings under the formal payment rule. The workflow compares the five definitions from Formal Conjectures and the remaining quantifiers and conclusion. This is a partial result on #719. The separate five-owner example uses [finite checks](checks/README.md).

## Two differences in the argument

1. **Orientation.** [OrOrient](formal/OrOrient.lean) uses Hall's theorem in place of tracing the three paths. In a connected component, the number of labels exceeds the number of available triples by at most one. If distinct choices are impossible, consider an inclusion-minimal deficient subfamily. Some triple receives three or more incidences. Two have agreeing bits. Assign these two labels to that triple. A minimal obstruction to Hall after reserving that triple would have to contain it among its original choices. The two labels just removed occur as symbols at the reserved triple. Counting both of them gives a spare choice in the obstruction, a contradiction. See [OrExcess](formal/OrExcess.lean) and [OrPair](formal/OrPair.lean). Hall then supplies the remaining choices, and [OrParity](formal/OrParity.lean) distinguishes the two forbidden transpositions.
2. **Payments.** The formal proof does not need to label the groups in Section 7. A row with two private members that cannot meet the local payment condition points to one [partner](formal/OrRescue.lean) with two reciprocal private members. Rows pointing both ways break the tie by selecting one saver. Each other moving row saves. A distinct partner outside the savers pays in full. If a partner saves in turn, [OrRelay](formal/OrRelay.lean) proves that it retains both required faces. Otherwise its chosen target would touch the original row, violating packing. This yields the same costs with the saver, donor and unused long-book counts taken from this policy.

## Reproduce from a clean checkout

Use Lean and Mathlib v4.33.1 on a system with Git, curl, Python 3 and the Lean toolchain. The workflow installs Lean on Ubuntu using the pinned helper in `ci`. The unmodified paper and the Python examples have their own job.

```bash
sha256sum --check SHA256SUMS
python3 -B ci/upstream.py --upstream
python3 -B ci/fetch.py
cd formal
lake exe cache get $(cat MathlibModules.txt)
lake build --wfail
lake env lean -DwarningAsError=true Audit.lean > ../axioms.txt
python3 -B ../ci/upstream.py --axioms ../axioms.txt
lake env leanchecker --fresh -v Audit
cd ..
python3 -B ci/negative-lean.py
```

The dependency fetch is for a clean directory. It checks out the precise revisions in the manifest. The release includes 43 local Lean files counting the audit module. The axiom check reads 149 reports and permits only `propext`, `Classical.choice` and `Quot.sound`. The fresh kernel replay is a separate step. The negative controls first recompile twelve unchanged copies of declarations, then change one premise or conclusion per copy. A proof error is required in each changed copy. Those tests measure sensitivity of these proofs to the edits. They do not decide whether the altered claims are true.
