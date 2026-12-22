# Music symbols and key signatures

Write a chord change, a rehearsal cue or the answer key for an ear training class in a plain text editor. Each shortcut starts with `:mu` and ends with a colon. Type it right after a letter or number to attach a symbol without a space.

| Type | Get |
| --- | --- |
| `B:muflat:maj7 to F:musharp:m` | B♭maj7 to F♯m |
| `:muquarter: = 96` | ♩ = 96 |
| `:mucrotchet: = 96` | ♩ = 96 |
| `:muquaver: :muquaverrest: :muquavers:` | ♪ 𝄾 ♫ |
| `Hold the C:munatural: for four beats` | Hold the C♮ for four beats |
| `:mu3s:` | A major / F♯ minor · F♯ C♯ G♯ |
| `:mu2f:` | B♭ major / G minor · B♭ E♭ |

## Getting started

Install from the Hub with `espanso install music-keys`. To remove it, run `espanso uninstall music-keys`. If you already use the standalone match file, remove that copy before installing the package so each trigger occurs only once.

Try typing `F:musharp:` in a blank note. If you forget a shortcut, open Espanso's search bar and try `crotchet`, `quaver rest`, `treble clef` or `F sharp minor`. Labels identify the symbols even if the preview font is missing a character. All matches are static text. The package uses no scripts, clipboard variables or network calls.

## Key signatures

Count the sharps (`s`) or flats (`f`) and put the number first. Use `:mu0:` for an empty key signature. Each line gives the major key, its relative minor and the affected notes in signature order. A raised leading tone in harmonic minor is written separately.

| Shortcut | Text inserted |
| --- | --- |
| `:mu0:` | C major / A minor · no sharps or flats |
| `:mu1s:` | G major / E minor · F♯ |
| `:mu2s:` | D major / B minor · F♯ C♯ |
| `:mu3s:` | A major / F♯ minor · F♯ C♯ G♯ |
| `:mu4s:` | E major / C♯ minor · F♯ C♯ G♯ D♯ |
| `:mu5s:` | B major / G♯ minor · F♯ C♯ G♯ D♯ A♯ |
| `:mu6s:` | F♯ major / D♯ minor · F♯ C♯ G♯ D♯ A♯ E♯ |
| `:mu7s:` | C♯ major / A♯ minor · F♯ C♯ G♯ D♯ A♯ E♯ B♯ |
| `:mu1f:` | F major / D minor · B♭ |
| `:mu2f:` | B♭ major / G minor · B♭ E♭ |
| `:mu3f:` | E♭ major / C minor · B♭ E♭ A♭ |
| `:mu4f:` | A♭ major / F minor · B♭ E♭ A♭ D♭ |
| `:mu5f:` | D♭ major / B♭ minor · B♭ E♭ A♭ D♭ G♭ |
| `:mu6f:` | G♭ major / E♭ minor · B♭ E♭ A♭ D♭ G♭ C♭ |
| `:mu7f:` | C♭ major / A♭ minor · B♭ E♭ A♭ D♭ G♭ C♭ F♭ |

## Symbols

Use either shortcut in a row. British names work for individual notes, beamed pairs and rests. For example, type `:mucrotchet:` for ♩ and `:mucrotchetrest:` for 𝄽. The closing colon keeps `:muquaver:` from expanding while you type `:muquavers:` or `:muquaverrest:`.

The number in a rest shortcut stands for the note value. For example, `:mur4:` is a quarter rest and `:mur8:` is an eighth rest. The shortcuts for the G, F and C clefs insert the clef symbol alone. The C clef's position on a staff distinguishes alto from tenor.

| Shortcut | Symbol | Name | Code point |
| --- | --- | --- | --- |
| `:musharp:` | ♯ | Sharp | `U+266F` |
| `:muflat:` | ♭ | Flat | `U+266D` |
| `:munatural:` | ♮ | Natural | `U+266E` |
| `:mudsharp:` | 𝄪 | Double sharp | `U+1D12A` |
| `:mudflat:` | 𝄫 | Double flat | `U+1D12B` |
| `:muwhole:` or `:musemibreve:` | 𝅝 | Whole note | `U+1D15D` |
| `:muhalf:` or `:muminim:` | 𝅗𝅥 | Half note | `U+1D15E` |
| `:muquarter:` or `:mucrotchet:` | ♩ | Quarter note | `U+2669` |
| `:mueighth:` or `:muquaver:` | ♪ | Eighth note | `U+266A` |
| `:mupair:` or `:muquavers:` | ♫ | Two beamed eighth notes | `U+266B` |
| `:musixteenths:` or `:musemiquavers:` | ♬ | Two beamed sixteenth notes | `U+266C` |
| `:musixteenth:` or `:musemiquaver:` | 𝅘𝅥𝅯 | Sixteenth note | `U+1D161` |
| `:mur1:` or `:musemibreverest:` | 𝄻 | Whole rest | `U+1D13B` |
| `:mur2:` or `:muminimrest:` | 𝄼 | Half rest | `U+1D13C` |
| `:mur4:` or `:mucrotchetrest:` | 𝄽 | Quarter rest | `U+1D13D` |
| `:mur8:` or `:muquaverrest:` | 𝄾 | Eighth rest | `U+1D13E` |
| `:mur16:` or `:musemiquaverrest:` | 𝄿 | Sixteenth rest | `U+1D13F` |
| `:mutreble:` | 𝄞 | G clef | `U+1D11E` |
| `:mubass:` | 𝄢 | F clef | `U+1D122` |
| `:mucclef:` | 𝄡 | C clef | `U+1D121` |
| `:mucommon:` | 𝄴 | Common time | `U+1D134` |
| `:mucut:` | 𝄵 | Cut time | `U+1D135` |
| `:muhold:` | 𝄐 | Fermata | `U+1D110` |
| `:mubreath:` | 𝄒 | Breath mark | `U+1D112` |
| `:murepeat:` | 𝄆 | Left repeat sign | `U+1D106` |
| `:muend:` | 𝄇 | Right repeat sign | `U+1D107` |
| `:mudouble:` | 𝄁 | Double barline | `U+1D101` |
| `:mufinal:` | 𝄂 | Final barline | `U+1D102` |
| `:musegno:` | 𝄋 | Segno | `U+1D10B` |
| `:mucoda:` | 𝄌 | Coda | `U+1D10C` |
| `:mudc:` | 𝄊 | Da capo | `U+1D10A` |
| `:muds:` | 𝄉 | Dal segno | `U+1D109` |

## Display and editing

Use a font with Unicode Musical Symbols coverage if clefs, barlines or rests appear as boxes. For a message going to many different devices, try ♩, ♪, ♫, ♬, ♯, ♭ and ♮ first. These are individual text characters. Staff placement, spacing and playback belong in notation software.

To keep only one or two shortcuts, copy the corresponding matches into your own match file under a single `matches:` key and remove the package. Change the trigger there if it conflicts with a shortcut you already use.
