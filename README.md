# Blockchain File Storage — Core Experiment (Review Draft)

An educational blockchain implementation that links transaction blocks using SHA-256 hashes and explores two proof-of-work nonce strategies: random selection and sequential increments. This review copy contains only the core algorithm and the original comparison script, not the Flask upload service or uploaded documents.

## Run checks

Python 3, standard library only: `python -m unittest discover -s tests -v`.

The original `POW_Comparison.py` runs experiments at difficulty levels 2–5. It can take substantial time and uses randomized inputs and concurrent mutation; its timings should not be treated as a reproducible benchmark or as evidence that one strategy is faster.

## Limitations

The system is an educational prototype, not secure or production-grade distributed file storage.

## Provenance — public release blocked

The supplied archive contains a Git remote pointing to https://github.com/codingBeast25/Blockchain-based-File-Storage.git. Original authorship and permissions are not established. Do not publish this source until the upstream license and the user's contribution have been verified. No license is assigned by this preparation.

## Architecture and technical decisions

`Block.py` computes SHA-256 digests from the block contents. `Blockchain.py` maintains pending transactions, links blocks and searches for a nonce meeting the configured difficulty. `POW_Comparison.py` is the original exploratory timing script. The validation path now treats the unmined genesis block separately and verifies contiguous indices, parent hashes and proof of work for subsequent blocks.

## Validation

Run `python -m unittest discover -s tests -v`. Tests cover hashing, mining, sequential proof, valid chains, tampering, missing blocks and invalid indices. This checks an educational single-process chain, not consensus among distributed nodes.

<!-- aitokeniartverse-phase-relationship -->
## AiTokeniartverse — Phase 2: Blockchain File Storage (2024)

This is the separate second phase of the AiTokeniartverse academic project, following [Phase 1: AI artwork and NFT creation](https://github.com/Neelesh-Babu/ai-nft-generator).

![Historical document transaction confirmation](docs/demo/document-transaction-confirmed.png)

[View the original Phase 2 document-upload and transaction demonstration](docs/demo/README.md).

The supplied original Phase 2 archive contains a Flask upload client and peer API branded AiTokeniartverse. The published code is the Python blockchain core and proof-of-work experiment; the historical Ethereum/MetaMask document-tokenization interface is not reproduced by this repository. Existing attribution and limitations apply.
