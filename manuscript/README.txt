An unbounded gap for independent feedback vertex sets in claw-free graphs. Answering the question of Dabrowski, Johnson, Paesani, Paulusma and Zamaraev
Haobo Ma and Wenlin Zhang
23 December 2026
CC BY 4.0   https://creativecommons.org/licenses/by/4.0/

Building the paper

Run the following command in this directory with Tectonic 0.17.0.

    tectonic note.tex

Alternatively, run pdflatex note.tex twice. The bibliography is in note.tex.

Finite checks

Run python3 verify.py with Python 3.9 or later. Only the standard library
is needed. The first ten edge indices, 0 through 9, follow the path in
Section 2. The remaining four follow the chords in the order given there.

The forest line counts feedback vertex sets by size among all 16,384
subsets of the line graph for k = 1. Each pair gives a size and a count.
The first list begins with (4, 8). The second list restricts the count to
independent sets and consists of (5, 6). The bipartite line counts sets
whose deletion leaves a bipartite graph, a separate condition.

The fan and triangle lines concern the examples in Theorem 3 and
Corollary 4 respectively. Each triple gives the ordinary minimum,
the independent minimum and the largest size of an inclusion-minimal
independent feedback vertex set. The ranges are r = 3 through 6 for
the fan and r = 3 through 4 for the triangle.

Scope of the proofs

DabrowskiIndependentFeedback.openProblem2 gives the fourteen-vertex
existence result. The lemmas ordinary_minimum and independent_minimum
establish the values four and five for that graph.
https://github.com/the-omega-institute/trureturing/blob/bf4be44ce6c232eb495d75eb5a4f94f1e890a613/D5/S3/Combinatorics/Graph/VertexDeletion/DabrowskiIndependentFeedback.lean

Sections 2 and 3 give the proofs for arbitrary k and r, the degree
threshold and the classification by forbidden induced subgraphs.
