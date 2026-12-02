# StudioNet proofs

[Deployed contract](https://explorer-studio.genlayer.com/address/0x1eA1352C95dD300FA450cB203D5F653080e41A23) ·
[Pinned source](https://github.com/Al1ranger/length-budget-codebook/blob/1ac154ddbe9adf826117bb261ea5e55de2ad3ce3/contracts/LengthBudgetCodebook.py) ·
[Machine-readable receipts and readbacks](PROOFS.json)

All three transactions finalized with `SUCCESS`, `MAJORITY_AGREE`, and recorded validator execution. The deployed source matched the pinned source after line-ending normalization. Both report readbacks returned the exact pinned source text and expected frequency counts.

| Transaction | Canonical one-bit symbol | Encoded message |
| --- | --- | --- |
| [Deploy](https://explorer-studio.genlayer.com/tx/0x6f438580b4d80e2b595d0790621c9ff60dc8eceffccc8839e6363f478f960942) | — | — |
| [Index ALPHA-heavy report](https://explorer-studio.genlayer.com/tx/0xc5609f5b3edc2e8a2ecd94cc4f9c08d9ffb06f4691dffb81de4401d13c0d6ade) | ALPHA | `000100101` |
| [Index BETA-heavy report](https://explorer-studio.genlayer.com/tx/0x086e2d2252e225dad289b96cad81b59d0112c0c8efe7fecfaad1fc7ba8e34579) | BETA | `1001001000101` |

For the fictional message `ALPHA,ALPHA,ALPHA,BETA,DELTA`, both live decode calls returned the original five symbols. Each codebook was independently checked for unique prefixes and a maximum codeword length of three.

`npm ci` followed by `node scripts/live.mjs --verify-only` rechecks the receipts, deployed source, evidence, and both round trips.
