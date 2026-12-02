# LengthBudgetCodebook

LengthBudgetCodebook compiles a canonical binary prefix code from published symbol frequencies and a maximum codeword length.

`index_report(coordinate, commitment)` accepts a GitHub path pinned to a full commit and the exact SHA-256 of the report. The source specifies two to six symbols, a limit of one to five bits per codeword, and the prose frequency report. The leader and validators independently fetch the full source, check its digest, and extract the current counts with an LLM. Consensus compares the complete evidence and the exact ordered vector.

The contract searches all feasible length vectors under the Kraft inequality. Lengths are nondecreasing in descending count order, with symbol order breaking frequency ties. The optimal length vector minimizes total weighted bits. When costs tie, the smaller length vector in frequency order wins. Canonical assignment then orders codewords by length and symbol. Missing counts yield UNKNOWN. A cap too short for the alphabet yields INFEASIBLE.

`get_report(commitment)` exposes the evidence, codebook, and objective value. `encode(commitment, message)` accepts up to 24 comma-separated symbols. `decode(commitment, bits)` returns the ordered symbols and rejects incomplete codewords.

The fictional fixtures use a five-symbol alphabet and a three-bit codeword limit. The same message takes 9 bits under the ALPHA-heavy frequencies and 13 bits under the BETA-heavy frequencies. The bit strings model the codewords directly.

Install `requirements-dev.txt`, then run `python -m pytest tests -q` and `genvm-lint check contracts/LengthBudgetCodebook.py`.

[Submission](SUBMISSION.md) · [StudioNet proofs](LIVE_PROOFS.md)
