# Kilohinta for Espanso

Finnish **kilohinta** (price per kilo, EUR/kg) snippets for [Espanso](https://espanso.org/):
the EUR/kg formula, per-pack-size multipliers for common coffee bag sizes
(100-1000 g), and worked examples, so offers can be compared by EUR/kg
instead of pack price. Pack sizes differ (450 g vs 500 g coffee bags are
the classic Finnish example), so the shelf price alone does not tell you
which offer is cheaper.

## Triggers

- `:kilohinta` - the formula with examples:
  "Kilohinta (EUR/kg) = hinta (EUR) x 1000 / paino (g). Esim. 5,49 EUR / 450 g = 12,20 EUR/kg; 6,00 EUR / 500 g = 12,00 EUR/kg."
- `:kilo100`, `:kilo200`, `:kilo250`, `:kilo300`, `:kilo400`, `:kilo450`,
  `:kilo500`, `:kilo750`, `:kilo1000` - the multiplier for that pack size,
  e.g. `:kilo450` expands to "450 g: EUR/kg = hinta x 2,222 (esim. 5,49 EUR -> 12,20 EUR/kg)"
- `:kilovert...` - a worked comparison showing the bigger pack can be
  cheaper per kilo even at a higher pack price.

Source repo: [kahvitarjous/espanso-kilohinta](https://github.com/kahvitarjous/espanso-kilohinta)

Live calculator: [Kahvi Tarjous kilohintalaskuri](https://kahvitarjous.com/kahvin-kilohinta/)

Maintainer: Kahvi Tarjous <support@kahvitarjous.com>. MIT license.
