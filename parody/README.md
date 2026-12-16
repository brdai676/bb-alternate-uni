# Parody Scripts & Side-by-Side Scene Reviews

Once an episode's rough riffs in [`episodes/`](../episodes/README.md) are ready for actual dialogue, draft them here as plain-text **Fountain** screenplay files!

## Folder layout

- [`scripts/`](scripts/) — Plain-text `.fountain` screenplay scenes (easy to read on GitHub, easy to edit in any text editor or Fountain app).
- [`reviews/`](reviews/) — Optional JSON scene-review pairings that render side-by-side against the original *Breaking Bad* scene in `build/review.html`.

## How to write a new script scene

1. Copy [`scripts/_template.fountain`](scripts/_template.fountain) to `parody/scripts/s01e03-krazy-8-sandwich.fountain` (name it with the episode code first so files sort cleanly!).
2. Use simple Fountain formatting:
   - `INT. LOCATION - DAY` for scene headings
   - `ALL CAPS` on its own line for character names
   - `[[Note in double brackets]]` for casting swaps, props, or variant tags (e.g., `[[Walt Jr. is played by Jason Momoa here.]]`)
3. Link your new script at the bottom of the matching episode sheet in `episodes/sXX/...`!

## Starter Scripts

- [`scripts/walt-jr-switch.fountain`](scripts/walt-jr-switch.fountain) — *The Toast* (`S01E01` Walt Jr. Cavill → Momoa hallway swap)
- [`scripts/garage-finale.fountain`](scripts/garage-finale.fountain) — *The Garage Finale* (`S05E09` Verne Troyer vs. Peter Dinklage abrupt ending)
