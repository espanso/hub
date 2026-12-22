# Train Horn Acoustics

Pure-YAML Espanso snippets for looking up **train horn** acoustics and common U.S. railroad horn signals. There are no shell commands or external scripts.

Use them as a memory aid when writing notes, incident summaries, or study material. They are not legal advice and they are not a substitute for the current Code of Federal Regulations or your railroad's operating rules and special instructions.

## Install

```bash
espanso install train-horn-acoustics
```

## Triggers

| Trigger | What it expands to |
|---|---|
| `:horn-invsq` | Inverse-square / spherical-spreading formula, including the familiar −6 dB per doubling of distance, plus a short caveat about real outdoor conditions |
| `:horn-fra-spl` | FRA locomotive horn sound-level limits in 49 CFR 229.129: 96–110 dB(A) at 100 ft forward of the locomotive |
| `:horn-xing` | Standard U.S. public grade-crossing pattern from 49 CFR 222.21: two long, one short, one long, with the 15–20 second timing rules |
| `:horn-gcor` | Common GCOR 5.8.2 whistle/horn signals (o = short, — = long), with a reminder to check the current rulebook |
| `:horn-norac` | Common NORAC Rule 19 whistle/horn signals, including the crossing pattern and the standing-train warning |
| `:horn-units` | 100 ft = 30.48 m, 1/4 mile = 1,320 ft, and an example inverse-square level table from 100 dB(A) at 100 ft |

## Sources

- [49 CFR 229.129](https://www.law.cornell.edu/cfr/text/49/229.129) (locomotive horn sound level)
- [49 CFR 222.21](https://www.law.cornell.edu/cfr/text/49/222.21) (when a locomotive horn must be used at a public crossing)
- GCOR Rule 5.8.2 and NORAC Rule 19, as published in current railroad rulebooks (confirm the edition that governs your railroad)

## Author

Horn Notes, contact info@hornguns.com. Background notes: [Horn Guns](https://hornguns.com/).

## License

MIT
