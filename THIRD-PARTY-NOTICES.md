# Sources

This repository uses the Python standard library.

The [article](paper.pdf) gives the mathematical sources and attribution. They include the formulation by Erdős and Sauer, the covering question of Aharoni and Zerbib, the private alternatives of C. Davis and contributors, and Javi Lopez's four-set lemma.

The article uses TeX Gyre Pagella text and math fonts. The source can be typeset with Tectonic. The generated PDF is included.

The general definitions, decomposition lemmas and build scripts reuse the author’s [previous Lean project](https://github.com/Javilop/erdos-719-twenty-three/tree/1cdd2979f1fab9fd198f8cba680d5607010e5f8e) under MIT. The replacement proofs in the Or modules are new. The exchange and pairing modules use the author’s earlier packing and covering methods. The original parts are MIT-licensed. The five definitions in [Statement.lean](formal/Statement.lean) come from Google DeepMind's [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/7f9b65c76dcfa68df420cf2418345bcdad40c19d/FormalConjecturesForMathlib/Combinatorics/Hypergraph/Finite.lean) under the [Apache License 2.0](formal/LICENSE-Formal-Conjectures.txt). The proof imports, namespacing and surrounding declarations were adapted to this project. The upstream definitions themselves are compared verbatim. Lean, Mathlib and their dependencies retain their respective licenses.
