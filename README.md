# Blockchain File Storage — Core Experiment (Review Draft)

An educational blockchain implementation that links transaction blocks using SHA-256 hashes and explores two proof-of-work nonce strategies: random selection and sequential increments. This review copy contains only the core algorithm and the original comparison script, not the Flask upload service or uploaded documents.

## Run checks

Python 3, standard library only: `python -m unittest discover -s tests -v`.

The original `POW_Comparison.py` runs experiments at difficulty levels 2–5. It can take substantial time and uses randomized inputs and concurrent mutation; its timings should not be treated as a reproducible benchmark or as evidence that one strategy is faster.

## Limitations

The original chain validator applies the mining difficulty to the genesis block, which was created without mining. This behavior is not fixed in this review copy. The system is an educational prototype, not secure or production-grade distributed file storage.

## Provenance — public release blocked

The supplied archive contains a Git remote pointing to https://github.com/codingBeast25/Blockchain-based-File-Storage.git. Original authorship and permissions are not established. Do not publish this source until the upstream license and the user's contribution have been verified. No license is assigned by this preparation.
