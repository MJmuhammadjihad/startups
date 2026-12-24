# Venture Atlas

Explore **7,239 startups in 36 markets** with a reported founding or establishment date between **23 December 2024 and 23 December 2026**, inclusive. The atlas also tracks legal formations and the evidence behind individual research decisions.

**[Download the standalone HTML](https://github.com/MJmuhammadjihad/startups/raw/refs/heads/main/VentureAtlas.html)** and open the saved file in a browser. Search, filtering, saved lists and CSV export work offline. Following a source link requires a connection. Saved profiles stay in the current browser when local storage is available.

![Venture Atlas home screen with regional totals and startup cards](docs/home.png)

## Explore the snapshot

| Region | Explore | Added in the latest review |
| --- | ---: | ---: |
| United States | 1,584 | 195 |
| Europe | 1,496 | 336 |
| India | 2,571 | 231 |
| East Asia | 1,140 | 9 |
| Southeast Asia | 448 | 3 |
| **Total** | **7,239** | **774** |

Choose **View 774 additions** for the newest entries. They include 558 previously unlisted companies and 216 Indian companies moved from Formations after their descriptions supplied a founding or establishment date. Each retains its original ID and incorporation date. Press `/` to search, use the arrow keys to move between open profiles and press Escape to close one. **Export CSV** includes every current result across all pages.

**Formations** holds 47,711 companies with in-window registrations. The business may be older than the legal entity. The total includes 231 newly linked companies from the review.

## Latest review

**Lead review** opens on the 1,579 entries that were unresolved in the [previous release](https://github.com/MJmuhammadjihad/startups/tree/c7223d276a581219e43aa6999cc8c83b4d647eed). Of these, 275 decisions changed. Only 23 are newly dated startups. The remaining 1,304 leads lack sufficient evidence for a decision. The review records the available evidence and uncertainties.

| Latest outcome | Earlier leads | Q4 filings | Total |
| --- | ---: | ---: | ---: |
| Founding year identified | 19 | 4 | 23 |
| Already listed | 1 | 0 | 1 |
| Legal date only | 174 | 57 | 231 |
| Outside the window | 9 | 4 | 13 |
| Date conflict | 5 | 2 | 7 |
| Unresolved | 1,004 | 300 | 1,304 |
| **Total** | **1,212** | **367** | **1,579** |

**Repeat SEC year** isolates 256 issuers that reported the same incorporation year in another filing. The detail view links to that filing. An amendment can repeat the original report, so this is a consistency check. Separate company evidence is required for a founding date.

The group buttons overlap. All 2,070 original and additional leads remain available, with current decisions reflected throughout. A reviewed company may also appear in Explore or Formations. [Read the research notes](research/README.md), [see the review screen](docs/leads.png) or [view the mobile layout](docs/maudit.png).

## Files

| File | Contents |
| --- | --- |
| [VentureAtlas.html](VentureAtlas.html) | Complete offline application, including the database, fonts, map and interface |
| [Additions](VentureAtlas-Additions.csv) | 774 entries added to Explore |
| [Latest review](VentureAtlas-Recheck.csv) | All 1,579 rechecked leads, evidence links and outcomes |
| [Related SEC filings](research/related-filings.csv) | 560 additional filing references for 264 issuers |
| [Follow-up](VentureAtlas-Followup.csv) | All 1,915 follow-up records with prior and current outcomes |
| [Original review](VentureAtlas-Lead-Review.csv) | Latest decisions on the original 1,639 leads |
| [Source data](data/) | All 57,020 records as UTF-8 JSON Lines, in display order |
| [Data guide](docs/DATA.md) | Field definitions, matching criteria, date rules and limitations |
| [Research archive](research/) | Historical scripts, source inventory and SEC checks |
| [Template](src/template.html) | Editable HTML, CSS, JavaScript and embedded assets |
| [Checksums](SHA256SUMS) | SHA-256 hashes of the release files |

## Build and verify

Python 3.10 or newer is sufficient to rebuild the app. Run these commands from the repository root.

```sh
python3 atlas.py check
python3 research/verify_review.py
python3 atlas.py build
python3 atlas.py check
```

The build reads the template and JSON Lines files, then rewrites `VentureAtlas.html`. The check compares the decoded database with its source files and validates IDs, links between records, date boundaries and exported evidence. The original build used Python 3.12. Different compression library versions can change the HTML hash while retaining identical decoded records.

The optional browser tests use Playwright for Python and Chromium. They exercise the app with networking disabled and compare the browser downloads byte for byte with the committed CSV files.

```sh
python3 -m pip install playwright
python3 -m playwright install chromium
python3 tests/browser.py
```

If Chromium is already on the system path, the browser installation step is optional. After intentional data changes, run `python3 atlas.py build`, then `python3 tests/browser.py --export` to regenerate the four exports before checking again. Run `sha256sum --check SHA256SUMS` on an unchanged release to verify file integrity.

## History and scope

- [First snapshot](https://github.com/MJmuhammadjihad/startups/tree/cff6bc0bed25ea5ec83da3be6b4ab385c5f5fe59) includes 3,868 profiles and 1,639 leads.
- [Expanded snapshot](https://github.com/MJmuhammadjihad/startups/tree/7ef7f63f1a83683a2f78909d84bcc4668922198a) includes 6,236 profiles, 47,478 legal formations, the first lead audit and 431 more filings.
- [First follow-up](https://github.com/MJmuhammadjihad/startups/tree/c7223d276a581219e43aa6999cc8c83b4d647eed) included 6,465 startups and 47,696 legal formations. It left 1,579 leads unresolved.
- The current release revisits that full queue on 24 December 2026 and keeps the original 23 December cutoff.

This is a public-source survey. Coverage varies substantially by region and source. Some matches are probable, and most follow-up leads still lack conclusive founding evidence. A listed office or portfolio country can differ from where the business began. The figures should not be used as a census or as regional startup formation rates.

See [source credits and reuse conditions](docs/DATA.md#credits-and-reuse) before redistributing the data. Some entries have noncommercial terms.
