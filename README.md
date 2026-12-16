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

The starter review uses the garage confrontation and the Walt Jr. actor-switch gag. The catalog currently covers three example performers and three photo listings. The plan defines how to measure the full census.

## Add an offline wiki reference

Save the English [Breaking Bad Wiki XML export](https://breakingbad.fandom.com/wiki/Special:Export) under the ignored `wiki/local/` folder. For a bulk `.7z` file from [Wiki Statistics](https://breakingbad.fandom.com/wiki/Special:Statistics), extract the XML there first.

```powershell
python tools/import_wiki.py wiki/local/breakingbad-episode-export.xml --scope selected-pages
python tools/review.py
```

For a full current-pages archive, pass its extracted XML path and use `--scope bulk-snapshot`. Each successful import replaces the local SQLite snapshot. The coverage report is written to `build/wiki-coverage.md`. It includes namespace counts, literal category and file references, episode matches, and exact cast matches from the episode Credits sections. A missing exact match calls for manual review. The side-by-side page links each matched episode to its imported revision and marks any curated cast rows found in that revision.

Git ignores the XML, archives, and SQLite database under `wiki/local/` and the generated views under `build/`. The review still builds from the curated catalog in a fresh checkout.
