# LengthBudgetCodebook — Optimal Prefix Codes from Published Frequencies

**Contribution type** Builder → Intelligent Contracts

LengthBudgetCodebook converts published frequencies into a canonical binary prefix code. It minimizes the number of weighted bits subject to the published maximum codeword length. Readers can encode and decode short messages against the immutable, content-addressed codebook.

The leader and validators independently fetch the full commit-pinned frequency report, check its SHA-256, and use an LLM to extract the current count of each symbol. Agreement compares the complete source and every ordered count exactly. The frequencies determine the codewords, and the external report also supplies the alphabet and the length cap.

The fictional fixtures both cap codewords at three bits. They swap the current frequencies of ALPHA and BETA, which changes the same five-symbol message from 9 bits to 13. Both codebooks have a minimum weighted cost of 43 bits on their respective distributions.

GenVM lint and five local tests passed. The tests compare the optimizer with exhaustive length assignments and cover round trips, altered evidence, unresolved frequencies, and infeasible length limits.

StudioNet finalized the deployment and both report registrations with majority agreement. Live encode and decode calls verified both codebooks against the same message. Deployed source matched the pinned repository source.

[GitHub repository](https://github.com/Al1ranger/length-budget-codebook) ·
[StudioNet deployment](https://explorer-studio.genlayer.com/address/0x1eA1352C95dD300FA450cB203D5F653080e41A23) ·
[Verified receipts](https://github.com/Al1ranger/length-budget-codebook/blob/main/LIVE_PROOFS.md)
