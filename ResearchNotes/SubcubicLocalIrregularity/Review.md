# Verification scope

An independent AI review checked the written graph reductions, the cactus and tree extension arguments, and the treatment of the only remaining path case. No substantive gap was found. Disconnected graphs are handled by restricting the decomposition to each component and reusing the three colors.

The three included Lean files certify the local and finite-state arguments identified in [the verification guide](README.md). The whole graph theorem remains a written proof, not a Lean theorem. The checks can be reproduced from this directory. The package has not been peer-reviewed.

The terminal bounds concern finite simple graphs of maximum degree at most three. They do not settle the revised conjecture in arbitrary maximum degree. The sharp example for the subcubic bound is the complete graph K4.
