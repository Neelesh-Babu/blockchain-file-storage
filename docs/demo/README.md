# AiTokeniartverse — Phase 2: document management

Historical project demonstration, 25 March 2024. The project is described by its contributor as the second phase of AiTokeniartverse, following the [AI artwork and NFT phase](https://github.com/Neelesh-Babu/ai-nft-generator).

## Document transaction request

![PDF upload and MetaMask request on Hardhat](document-transaction-request.png)

The original interface displays a selected PDF and asks the user to confirm a transaction. MetaMask shows a Hardhat development-network request with a zero ETH transfer amount and an estimated gas fee. These are development-network values, not evidence of a paid transaction.

## Confirmation screen

![Original application showing a blockchain transaction confirmation message](document-transaction-confirmed.png)

The application displays a transaction-confirmation message. The original recording also shows transaction identifiers, a timestamp and a QR code below this panel; the lower portion was omitted for privacy. This is historical UI evidence, not independent verification of a transaction or a current live deployment.

## Source coverage and limitations

The supplied original Phase 2 archive contains a Python blockchain implementation, a Flask file-upload client and peer API, local file storage, and a proof-of-work comparison experiment. Its HTML templates use the AiTokeniartverse name. The current public repository contains the Python core and tests, not the Flask client/peer service or the complete Ethereum wallet and document-tokenization implementation depicted above. Do not infer that the full PDF/QR workflow can be reproduced from the current repository or that document contents were stored on Ethereum. The original source attribution and redistribution conditions remain applicable.

These two screenshots are cropped excerpts of the original recording (taskbar/playback controls and the QR-code region omitted); the application content has not been recreated.
