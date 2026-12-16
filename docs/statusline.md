# Status line

A compact status line showing that the system is active, plus the model, git branch, and
context-window pressure:

```
◆ ces · Opus 5 · main · ▅▅▅░░ 45%
```

The bar shifts colour as context fills, so pressure is visible before a compaction surprises you.

**Cost**: ~3.8ms per run, and it runs roughly once per turn. Claude Code triggers the status
line on session start and on each new assistant message, debounced at 300ms, cancelling an
in-flight run if a new trigger arrives — it is event-driven, not a render loop.

Two deliberate choices keep it cheap:

- **No `refreshInterval`.** Setting it would add a timed run every N seconds for data that only
  changes between turns.
- **No subprocesses.** The branch is read from `.git/HEAD` directly rather than by running
  `git`, and the JSON is parsed with bash parameter expansion rather than `jq` or `python`.
  One process per run instead of five or six.

Every segment degrades independently: a missing field drops its segment rather than blanking
the line, and the script exits 0 on any input, including malformed JSON. `NO_COLOR` is honoured.

If you already have a `statusLine` configured, `setup.sh` leaves it alone and tells you how to
switch.

## Themes

```bash
bash ~/.claude/statusline/ces-statusline.sh --themes   # preview them all
```

| Theme | Look |
|-------|------|
| `ghost` | dark violet, escalating to hot magenta under pressure (default) |
| `ember` | warm oranges and browns |
| `matrix` | terminal green, yellow at the top end |
| `ice` | cold blues |
| `mono` | no hue — weight only |
| `default` | the original blue-grey |

Set one with `CES_THEME=matrix` in your shell, or change `THEME` near the top of the script.
An unknown name falls back to `default` rather than breaking the line.

Every theme escalates its bar colour with context pressure, whatever its hue — the signal has
to survive the palette. Dim text stays legible on a dark background, which is why the deepest
end of each ramp is avoided. Swap `GLYPH` for anything your font renders.

## Banner

`CES_BANNER=full` or `CES_BANNER=small` draws pixel art above the info line. The art has three
tiers, and the model running the session picks one:

| Tier | Skeleton | Holes | Pupil (working) | Set by |
|------|----------|-------|------------------|--------|
| 0 | theme palette | black | red | anything unmatched |
| 1 | flat red | black | amber | `CES_HEAVY_MODELS` — default `opus` |
| 2 | flat black | grey | cyan | `CES_APEX_MODELS` — default `fable` |

```
   ▄▄▄▄▄▄▄▄▄         █▄           ▄█         █▄           ▄█
 █████████████       ▀██▄▄▄▄▄▄▄▄▄██▀         ▀██▄▄▄▄▄▄▄▄▄██▀
███████████████       █████████████           █████████████
███████████████      ███████████████         ███████████████
     tier 0              tier 1 (red)          tier 2 (black)
```

Tiers 1 and 2 each repaint the *whole* skeleton — dome, mass and horns alike — as one flat
colour rather than the theme's own shaded bone tones: tier 1 to red, tier 2 to the true black
its horns already used. No shading survives in either, deliberately — a multi-tone ramp only
muddied the silhouette, and the form reads better carried entirely by the sockets, nasal
cavity and tooth gaps punched through a flat field. Tier 2's holes move to a mid-grey (`238`)
rather than true white or the skeleton's own black: white read as too harsh against the void,
and black would vanish into it. Tier 1's holes stay true black — red against black needs no
grey step to separate.

Both repainted tiers also move the working-state pupil off red, which stops reading as a glow
once the skeleton itself is red or black — each gets its own colour instead of sharing one:
amber (`226`) at tier 1, cyan (`51`) at tier 2, picked to clear both that tier's skeleton and
its holes rather than reuse a tone already in the palette there. Tier 0 is the only one that
keeps the theme's palette and the red pupil. Only the banner repaints — the info line keeps
the theme's text colours and stays legible at every tier.

Both lists are **family substrings**, matched case-insensitively against the model's display
name:

```bash
export CES_HEAVY_MODELS="opus"          # the defaults
export CES_APEX_MODELS="fable"

export CES_APEX_MODELS="fable titan"    # add a family: one word
```

Substrings rather than exact model ids is the deliberate part: `opus` keeps matching across
`Opus 4.1`, `Opus 5`, `claude-opus-5` and whatever version comes next, so a release does not
require an edit here. A model matching neither list — one you never listed, one that has been
retired, or a payload with no model field at all — falls to tier 0. The check never fails
closed and never blanks the line. Apex is tested first, so a model in both lists gets the
heavier look.

Only the crown row branches on tier, and the palette is resolved in one place before any escape
code is built, so the skull stays defined once and the horns cannot drift out of alignment with
it. Both sizes hold a fixed grid — 15 columns for `full`, 13 for `small` — which
`ces-statusline.sh --test` enforces on every tier.

Hide the banner with `/banner`, or `touch ~/.ces-no-banner`.
