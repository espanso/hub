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
- `:kilo100g`, `:kilo200g`, `:kilo250g`, `:kilo300g`, `:kilo400g`, `:kilo450g`,
  `:kilo500g`, `:kilo750g`, `:kilo1000g` - the multiplier for that pack size,
  e.g. `:kilo450g` expands to "450 g: EUR/kg = hinta x 2,222 (esim. 5,49 EUR -> 12,20 EUR/kg)".
  The trailing `g` keeps every trigger unambiguous (no trigger is a prefix
  of another). Finnish decimal commas are used in example prices
  (5,49 EUR = 5.49 EUR); multipliers have no thousands separators
  (`x 10`, not `x 10,000`).
- `:kilovertailu` - a worked comparison showing the bigger pack can be
  cheaper per kilo even at a higher pack price.

Source repo: [kahvitarjous/espanso-kilohinta](https://github.com/kahvitarjous/espanso-kilohinta)

Homepage: [Kahvi Tarjous kilohintalaskuri](https://kahvitarjous.com/kahvin-kilohinta/)

Maintainer: Kahvi Tarjous <support@kahvitarjous.com>. MIT license.
