# Breaking Bad Alternate Universe

Start with the [repository plan](docs/PLAN.md) and the [casting conversation notes](breaking-bad-alternate-universe.md).

From the repository root, run:

```powershell
python tools/review.py
Start-Process .\build\review.html
```

The page opens from disk. Rebuild it after editing the catalog, a review, or a script.

| Path | What to edit |
| --- | --- |
| [original/lineage.json](original/lineage.json) | Works, episode and scene anchors, original performers, and evidence links |
| [parody/reviews](parody/reviews) | One review per scene or linked sequence, including proposed choices and follow-up decisions |
| [parody/scripts](parody/scripts) | Original scripts in Fountain-style plain text |
| [media/wiki-photos.json](media/wiki-photos.json) | Wiki discovery sources and file-level photo records |
| [tools/review.py](tools/review.py) | Local validation and side-by-side review generator |
| [tools/import_wiki.py](tools/import_wiki.py) | Offline MediaWiki XML import and coverage reporting |
| [tools/wiki_index.py](tools/wiki_index.py) | Searchable local episode and cast index built by the review generator |

The starter review uses the garage confrontation and the Walt Jr. actor-switch gag. The catalog currently covers three example performers and three photo listings. The plan defines how to measure the full census.

## Add an offline wiki reference

Save the English [Breaking Bad Wiki XML export](https://breakingbad.fandom.com/wiki/Special:Export) under the ignored `wiki/local/` folder. For a bulk `.7z` file from [Wiki Statistics](https://breakingbad.fandom.com/wiki/Special:Statistics), extract the XML there first.

```powershell
python tools/import_wiki.py wiki/local/breakingbad-episode-export.xml --scope selected-pages
python tools/review.py
```

For a full current-pages archive, pass its extracted XML path and use `--scope bulk-snapshot`. Each successful import replaces the local SQLite snapshot. The coverage report is written to `build/wiki-coverage.md`. It includes namespace counts, literal category and file references, episode matches, and exact cast matches from the episode Credits sections. A missing exact match calls for manual review. The side-by-side page links each matched episode to its imported revision and marks any curated cast rows found in that revision.

Git ignores the XML, archives, and SQLite database under `wiki/local/` and the generated views under `build/`. The review still builds from the curated catalog in a fresh checkout.

### Archived English wiki

The [January 23, 2026 Internet Archive snapshot](https://archive.org/details/wiki-breakingbad.fandom.com-20260123) includes a compressed revision history and separate title and media inventories. Extract the history XML into `wiki/local/`. For Zstandard readers that enforce a memory limit, allow a large decoding window for this archive.

```powershell
python tools/import_wiki.py wiki/local/breakingbad.fandom.com-20260123-history.xml --scope bulk-snapshot
python tools/review.py
```

The importer keeps the latest revision of each page in the supplied XML. It accepts repeated records with identical page data and rejects conflicting duplicates. Rebuilding from an older snapshot can select earlier revisions than a recent page export. Keep each input file to reproduce either view.

Open `build/wiki-index.html` to search by actor, role, episode title or season and episode number. The index recognizes the two series' episode infoboxes and the film title. It extracts explicit actor and role links in Credits sections. Review unusual casting, multiple roles and unlinked names against the linked revisions.
