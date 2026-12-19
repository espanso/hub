# Paymos Crypto Payments Developer Snippets

Pure-YAML Espanso text-expansion snippets for developers integrating the [Paymos](https://paymos.io/) Merchant API. Expand verified HTTP/JSON request templates, HMAC-SHA256 signing headers, webhook verification checklists, RFC 9457 `ProblemDetails` error responses, and canonical asset, network, fiat currency, and invoice status references directly in your editor, REST client, or terminal.

**Security guarantee:** Contains **zero** shell commands (`type: shell`), **zero** external scripts (`type: script`), and **zero** live credentials. Every match is pure YAML using static text, cursor hints (`$|$`), and built-in Espanso interactive forms.

## About Paymos

[Paymos](https://paymos.io/) is a custodial crypto payment processor with unified double-entry merchant balances per asset (kept separately in the Paymos ledger) and self-serve onboarding with no KYC or KYB gating Sandbox or Production at sign-up:

- **Supported assets:** 4 stablecoins (`USDT`, `USDC`, `USD1`, `DAI`, 2 decimal places) and 1 gold-backed asset (`XAUT`, 6 decimal places) — see [Supported Currencies](https://paymos.io/docs/supported-currencies).
- **Supported networks:** 13 mainnet deposit networks (`TRC20`, `ERC20`, `BEP20`, `POLYGON`, `ARBITRUM`, `OPTIMISM`, `BASE`, `TON`, `AVAX`, `SOL`, `NEAR`, `SUI`, `PLASMA`) and 11 withdrawal networks (`NEAR` and `SUI` are deposit-only).
- **Fiat pricing:** 45 ISO 4217 fiat currencies with exact minor-unit decimal precision (`0`, `2`, or `3` decimal places).
- **Pricing:** `1.0%` standard processing fee per settled incoming transfer (reduced down to `0.3%` on request for high-volume merchants) and `0%` Paymos withdrawal commission (disclosed subsidised network fee only) — see [Pricing](https://paymos.io/pricing).

## Install

```bash
espanso install paymos-dev-snippets
```

Restart Espanso if needed (`espanso restart`), then type any `:pm-*` trigger in any application.

## Triggers

| Trigger | Description |
|---|---|
| `:pm-invoice` | Interactive form generating a `POST https://api.paymos.io/v1/invoices` HTTP + JSON request (`project_id`, `amount`, `currency`, `external_order_id`) |
| `:pm-cancel` | Interactive form generating a `POST https://api.paymos.io/v1/invoices/{id}/cancel` request with required `{"reason": "..."}` (`1..500` chars, `awaiting_client` only) |
| `:pm-channel` | Interactive form generating a `POST https://api.paymos.io/v1/payment-channels` request (`project_id`, `external_id`) |
| `:pm-refund` | Interactive form generating a `POST https://api.paymos.io/v1/refunds` request with `mode` choice (`full` or `overpayment`) |
| `:pm-withdraw` | Interactive form generating a `POST https://api.paymos.io/v1/withdrawals` Payout-key (`rk_`) request scoped to the 11 withdrawal networks and 5 assets |
| `:pm-hmac` | Canonical 5-line HMAC-SHA256 signing string, `Authorization: HMAC-SHA256`, `X-Request-Timestamp`, and empty-body `""` reference |
| `:pm-webhook` | `X-Webhook-Signature` verification checklist (raw bytes, multi-`v1=` rotation, body `event_id` dedup) and all 18 canonical webhook event names |
| `:pm-problem` | Interactive RFC 9457 `ProblemDetails` (`application/problem+json; charset=utf-8`) response template with `X-Content-Type-Options: nosniff` and `Cache-Control: no-store` |
| `:pm-assets` | Canonical list of 4 stablecoins (`USDT`, `USDC`, `USD1`, `DAI`, 2dp), gold-backed `XAUT` (6dp), and 13 deposit / 11 withdrawal networks (`NEAR` and `SUI` deposit-only) |
| `:pm-fiats` | All 45 supported ISO 4217 fiat currency codes grouped by exact minor-unit decimal places (`0dp`, `3dp`, `2dp`) |
| `:pm-statuses` | All 9 canonical `InvoiceStatus` wire values (4 non-terminal, 5 terminal) plus `paid_late_at` note-only semantics |
| `:pm-sandbox` | Sandbox simulation route templates on `https://api.paymos.io/v1/sandbox/...` for invoices, payment channels, refunds, and withdrawals using `pk_test_...` / `rk_test_...` |
| `:pm-checkout` | Hosted Checkout URL template (`https://checkout.paymos.io/invoice/$|$`) with cursor positioned for the invoice ID |

## Wire Contract Highlights

- **Single shared API host:** Both Production and Sandbox run on `https://api.paymos.io`. Environment selection is driven solely by the API key prefix (`pk_live_*` / `rk_live_*` vs `pk_test_*` / `rk_test_*`).
- **HMAC-SHA256 request signing:** Sign `{timestamp}\n{UPPERCASE_METHOD}\n{path}\n{query}\n{body_hash}` where `body_hash` is the lowercase hex SHA-256 of the exact UTF-8 request body, or the empty string `""` when there is no body.
- **Webhook verification:** Verify `X-Webhook-Signature: t={unix},v1={64-lower-hex}` over `{t}.{raw_utf8_body}` in constant time across all `v1=` entries during secret rotation, deduplicate on the verified JSON body `event_id`, and re-fetch terminal invoices via `GET /v1/invoices/{id}`.

## Documentation & Resources

- [Paymos Home](https://paymos.io/)
- [API Overview & Authentication](https://paymos.io/docs/overview)
- [Official Server SDKs](https://paymos.io/docs/server-sdks)
- [Webhooks Guide](https://paymos.io/docs/webhooks)
- [Webhook Signature Verification](https://paymos.io/docs/webhooks/verify)
- [Supported Currencies & Networks](https://paymos.io/docs/supported-currencies)
- [Sandbox Testing Guide](https://paymos.io/docs/testing)
- [Error Codes (RFC 9457 ProblemDetails)](https://paymos.io/docs/errors/codes)
- [Pricing](https://paymos.io/pricing)

## License

MIT — Copyright (c) 2026 Paymos Labs
