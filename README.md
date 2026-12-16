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

The starter review uses the garage confrontation and the Walt Jr. actor-switch gag. The catalog currently covers three example performers and three photo listings. The plan defines how to measure the full census.
