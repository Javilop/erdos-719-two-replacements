# Two private replacements in every rank

**Javi Lopez · 18 December 2026** · [Article](paper.pdf) · [TeX](paper.tex) · [Lean 4](LEAN.md) · [Verification workflow](https://github.com/Javilop/erdos-719-two-replacements/actions/workflows/verify.yml)

Let F be any finite family of distinct k-sets, k ≥ 3. Two sets touch if they share k − 1 points. A packing consists of pairwise avoiding sets. A private replacement touches exactly one member of a fixed maximum packing M and lies outside M.

**Theorem.** If p rows of M have fewer than two private replacements, one can cover F by at most (k − 1)|M| + p faces of size k − 1. In particular two replacements at every row suffice even when both pass through the same face. Section 8 gives a stronger bound with savings.

For the family of complete (r + 1)-vertex subgraphs of an r-uniform hypergraph, the result gives the decomposition bound in [Erdős Problem 719](https://www.erdosproblems.com/719) whenever the bound in Section 8 is at most r|M|. This is a partial result. The exchange lemma permits any number of owners, and a five-owner example shows why giving just one of them a single option can obstruct that exchange.

## The argument

Two feasible alternatives at an owner define an edge between unordered triples. Every collision is a transposition at a common endpoint. The multigraph has at most one more edge than vertices in each connected component. In the case of equality its core has three paths between two branch vertices. Two of the three incident codes at a branch vertex have the same parity, which determines a compatible orientation. A grouping argument on a partition into pairs handles the books where one replacement can be lost.

Sections 2 and 5 give the relationship to the distinct-face method of C. Davis and contributors and to [the earlier four-set result](https://github.com/Javilop/erdos-719-link-covers/blob/055b73d370aba5a876f3db7c966438d5b02333a7/paper.pdf).

## Reproduction

```sh
python3 -B checks/verify.py
sha256sum --check SHA256SUMS
```

The [checks](checks/README.md) require Python 3.10 or later and its standard library. On macOS use `shasum -a 256 -c SHA256SUMS`. [SHA256SUMS](SHA256SUMS) records the source files, PDF and finite test record. The [Lean 4 supplement](LEAN.md) proves the exchange lemma, Theorem 1 for every k ≥ 3 and the conditional decomposition result. It gives alternative arguments for the orientation and the payment rule. The example in Section 9 is checked separately in Python.

## Attribution and licensing

Javi Lopez directed the research with extensive assistance from OpenAI Codex for mathematics, searches, programming, tests, and preparation and revision of the text. See [sources](THIRD-PARTY-NOTICES.md), [citation](CITATION.cff), [MIT for code](LICENSE), and [CC BY 4.0 for text and data](LICENSE-DATA).

## Correction to the comparison

The correction in version 1.1.1 concerns the comparison with [Aharoni and Zerbib, Conjecture 1.10](https://arxiv.org/abs/1611.07497). For rows of size *j*, the factor *j* − 1 used for Erdős–Sauer coincides with their conjectured factor ⌈(*j* + 1)/2⌉ for *j* = 3 and 4. Their factor is smaller from *j* = 5 on. The inequalities proved here and the formal statements are unchanged.
