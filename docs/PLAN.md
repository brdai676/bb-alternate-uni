# Repository plan

## 1. Map the screen works and their chronology

Start with *Breaking Bad*, *Better Call Saul*, and *El Camino*. Build an episode and film ledger in release order, then add story order at the scene level. Flashbacks, time jumps, and overlapping events make a single chronological sort by episode misleading. Keep a source and a certainty level for any story date. Record earlier and later scenes with links when the relative order is known and the date is uncertain.

Add minisodes, in-universe extras, adaptations, animation, aftershows, and tie-ins to the same work inventory. Record the relationship to the core works and the evidence for any continuity claim. Start discovery with the [wiki timeline](https://breakingbad.fandom.com/wiki/Timeline), [wiki work index](https://breakingbad.fandom.com/wiki/Breaking_Bad_Wiki), and [AMC's franchise coverage](https://www.amc.com/blogs/amc-premiere-date-el-camino-breaking-bad-marathon--1004392). An episode is ready for detailed review once its source, release slot, and scene anchors are recorded. Capture timecodes against a named edition when available.

## 2. Build the complete original-cast census

Audit each main-series episode, each *Better Call Saul* episode, and the film against screen credits or distributor credits where available. Give each performer, character, work, and appearance its own identifier. A credit joins a performer to a role in a specific installment. Track guest roles, voice roles, reused footage, doubles when credited, and multiple performers for one character. Record uncredited claims with their evidence and review status.

Compare the credit ledger with the [wiki's franchise cast category](https://breakingbad.fandom.com/wiki/Category:Cast_Members) and the [series cast category](https://breakingbad.fandom.com/wiki/Category:Breaking_Bad_Cast). Reconcile wiki-only entries, credits without identified performers, aliases, and any duplicate pages. A complete credit census requires a reviewed row for every in-scope installment and an explained status for each discrepancy. Publish coverage counts by work and installment, even during partial population.

## 3. Inventory the cast photos available on Breaking Bad Wiki

For every performer, inspect their actor page, each character page and gallery, character-image subcategories, episode stills and promotional images. Include credited cast in group photographs and distinguish actor portraits, character stills, behind-the-scenes photos, and publicity images. Store one row per wiki file, with the files linked to any known performers, characters, episodes, and discovery pages. Count thumbnail variants once. Mark a file with an uncertain depicted person accordingly. Keep a dated source-sweep ledger that records the pages checked, pagination, inaccessible items, unresolved identities, and whether the pass completed.

Save the file-page URL and filename even when the reuse status is unknown. Record creator, credit line, licence or permission evidence, and review date as they become available. Store photo copies in the ignored `media/local/` folder only when the intended use is supported by the file's permission or licence. A public-facing copy or embed has its own reuse decision. Fandom describes its image uploads and file-specific attribution separately from its wiki-text licensing. [Fandom's image reuse guidance](https://support.fandom.com/hc/en-us/articles/360035075654-I-want-to-reuse-text-or-images-from-a-Fandom-wiki)

Start with the [character image index](https://breakingbad.fandom.com/wiki/Category:Character_images), [official episode photos](https://breakingbad.fandom.com/wiki/Category:Episode_official_photos), and [promotional images](https://breakingbad.fandom.com/wiki/Category:Promotional_images). For the initial inventory, search indexing exposed category listings while direct automated access to Fandom wiki pages was blocked. Treat discoverability and verified file contents as separate fields. Measure coverage against a dated set of accessible wiki pages and list any gaps.

## 4. Write and review the parody alongside the source

For each rewritten sequence, put the original scene description and its citation on the left and the original parody draft on the right. Track whether a beat is kept, changed, moved, added, or dropped. Use stable decision identifiers for any consequential story choice, cast variant, joke, or running gag. Give each decision a rationale, status, continuity check, and source. Once approved, record who approved it and when. Keep rejected variants and link replacements when a choice changes.

Track each recurring gag's setup, repetitions, escalation, and payoff across script files. A single casting plan can span several scenes and involve deliberate swaps, so track the performer per appearance and list anything that should carry over, such as props or ongoing relationships. A scene review closes after its choices are recorded, linked decisions are resolved or explicitly deferred, and later scenes affected by the change have been checked. The starter editor keeps those checks in the review records while the script remains plain text.

## 5. Expand the working environment in passes

1. **Starter slice.** Review the garage finale concept and the Walt Jr. switch. Confirm the comparison layout and fields work with real material.
2. **Episode and credits ledger.** Finish the core work inventory and verify the first full season against credits before widening the census in batches. Add one episode file at a time once the catalog outgrows a single index.
3. **Photo coverage.** Work performer by performer with a dated sweep, then reconcile episode and promo galleries for photos missed by actor pages. Track totals for discovered, file-verified, licensed for the intended use, and files with gaps.
4. **Script and continuity pass.** Break each draft into stable scene anchors as full episodes take shape. Add a cross-script search and report for repeated jokes, dangling setups, casting variants, and dropped original consequences once enough records exist to justify it.

## Architecture decision

**Status:** Proposed and implemented for the starter slice.

Store reviewable facts and decisions in JSON, scripts in plain text, and generated views outside version control. A shared spreadsheet would make the roster easy to filter, while pairing it with scripts and evidence would require additional synchronization. A database and live editor make sense when multi-user editing or query volume justifies them. The local HTML viewer reads the same files Git diffs, runs from disk, and takes a single build command.
