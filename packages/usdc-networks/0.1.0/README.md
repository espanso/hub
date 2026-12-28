# USDC payment notes

USDC is a digital token issued by [Circle](https://www.circle.com/usdc) and designed to track the US dollar. It runs on multiple blockchain networks. A request for "100 USDC" alone leaves the sender guessing which network to use.

Choose a shortcut and pick a line of plain text to insert. For example, a freelancer who accepts payments on Base can type `:usdc-net` and select **Base (chain 8453)**.

> Native USDC on Base (chain 8453). Please confirm the receiving network and address before sending.

| Shortcut | When to use it |
| --- | --- |
| `:usdc-net` | Specify the network when requesting payment. |
| `:usdc-check` | Ask whether the recipient can accept USDC on your network. |
| `:usdc-hold` | Pause a payment if the network, asset or address is unclear. |

The network menus cover Arbitrum One, Base, Ethereum, Polygon PoS and Solana mainnet. Verify the receiving details separately with the recipient.

All choices work offline. They contain no addresses, token identifiers or links. No scripts, clipboard access, wallet connection or network requests are involved.

I work on Bitpont. Its [bridge guide](https://www.bitpont.com/help/bridge/) explains how to check both networks when a transfer crosses chains. Bitpont can earn fees on eligible transfers. You can use these shortcuts without it.
