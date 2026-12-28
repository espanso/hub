# USDC Networks

When requesting USDC, specify which network the recipient supports. Type a trigger and select an entry to insert plain text.

| Trigger | What you choose | What gets inserted |
| --- | --- | --- |
| `:usdc-net` | Receiving network | A payment note with the network and a reminder to check the destination |
| `:usdc-token` | Network for a token check | A labelled native USDC contract or mint for comparison |
| `:usdc-route` | Optional swap or bridge direction | A link to the selected route on Bitpont |

For example, type `:usdc-net` and select **Base (chain 8453)** to insert the following note.

> Native USDC on Base (chain 8453). Please confirm the receiving network and address before sending.

The network and token menus cover Arbitrum One, Base, Ethereum, Polygon PoS and Solana mainnet. Check [Circle’s current token identifiers](https://developers.circle.com/stablecoins/usdc-contract-addresses) before relying on a saved value. **Never send funds to a token contract or mint.** Obtain the recipient’s address separately.

The optional route picker covers USDC bridges between Solana and each of the four other networks in both directions, plus SOL and USDC swaps on Solana. For example, choosing **USDC · Base → Solana** inserts the [Base to Solana link](https://www.bitpont.com/bridge/base/usdc/solana/usdc/). Availability depends on a fresh quote. Bitpont can earn [fees](https://www.bitpont.com/fees/) on eligible transactions.

Requires Espanso 2.1.2 or newer for Choice. The menus work locally. They use no scripts, read no clipboard contents and make no network requests. Selecting a route inserts text without opening a browser, connecting to a wallet or initiating a transfer.
