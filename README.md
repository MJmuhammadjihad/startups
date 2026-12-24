# Venture Atlas

Explore **6,465 startups in 36 markets** with a reported founding or establishment date between **23 December 2024 and 23 December 2026**, inclusive. The atlas also tracks legal formations and the evidence behind individual research decisions.

**[Download the standalone HTML](https://github.com/MJmuhammadjihad/startups/raw/refs/heads/main/VentureAtlas.html)** and open the saved file in a browser. Search, filtering, saved lists and CSV export work offline. Following a source link requires a connection. Saved profiles stay in the current browser when local storage is available.

![Venture Atlas home screen with regional totals and startup cards](docs/home.png)

## Explore the snapshot

| Region | Explore | Added in the latest review |
| --- | ---: | ---: |
| United States | 1,389 | 138 |
| Europe | 1,160 | 61 |
| India | 2,340 | 17 |
| East Asia | 1,131 | 9 |
| Southeast Asia | 445 | 4 |
| **Total** | **6,465** | **229** |

Use **View 229 additions** to see the latest entries. These include 216 new company records and 13 companies moved from Formations after more precise evidence became available. Press `/` to search, use the arrow keys to move between open profiles and press Escape to close one. **Export CSV** includes every result in the current selection, across all pages.

**Formations** holds 47,696 additional companies whose legal registration falls within the window. A business may have started earlier or changed its legal structure. These records stay separate from Explore.

**Lead review** holds 2,070 research records. The follow-up covered 1,484 previously unresolved leads and 431 additional funding filings. Many reviews link to profiles in the other collections, so adding review counts to company counts would double-count businesses.

| Follow-up outcome | Earlier leads | Q4 filings | Total |
| --- | ---: | ---: | ---: |
| Founding year identified | 35 | 9 | 44 |
| Already listed | 3 | 2 | 5 |
| Legal date only | 183 | 49 | 232 |
| Outside the window | 21 | 3 | 24 |
| Date conflict | 30 | 1 | 31 |
| Unresolved | 1,212 | 367 | 1,579 |
| **Total** | **1,484** | **431** | **1,915** |

Open a lead to inspect its previous outcome, checks, evidence links and any matched profile. [See the review screen](docs/leads.png) or [the mobile layout](docs/maudit.png).

## Files

| File | Contents |
| --- | --- |
| [VentureAtlas.html](VentureAtlas.html) | Complete offline application, including the database, fonts, map and interface |
| [Additions](VentureAtlas-Additions.csv) | 229 entries added to Explore |
| [Follow-up](VentureAtlas-Followup.csv) | All 1,915 follow-up records with prior and current outcomes |
| [Original review](VentureAtlas-Lead-Review.csv) | Latest decisions on the original 1,639 leads |
| [Source data](data/) | All 56,231 records as UTF-8 JSON Lines, in display order |
| [Data guide](docs/DATA.md) | Field definitions, matching criteria, date rules and limitations |
| [Research archive](research/) | Historical scripts, source inventory and SEC checks |
| [Template](src/template.html) | Editable HTML, CSS, JavaScript and embedded assets |
| [Checksums](SHA256SUMS) | SHA-256 hashes of the release files |

## Build and verify

Python 3.10 or newer is sufficient to rebuild the app. Run these commands from the repository root.

```sh
python3 atlas.py check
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

If Chromium is already on the system path, the browser installation step is optional. After intentional data changes, run `python3 atlas.py build`, then `python3 tests/browser.py --export` to regenerate the three exports before checking again. Run `sha256sum --check SHA256SUMS` on an unchanged release to verify file integrity.

## History and scope

- [First snapshot](https://github.com/MJmuhammadjihad/startups/tree/cff6bc0bed25ea5ec83da3be6b4ab385c5f5fe59) includes 3,868 profiles and 1,639 leads.
- [Expanded snapshot](https://github.com/MJmuhammadjihad/startups/tree/7ef7f63f1a83683a2f78909d84bcc4668922198a) includes 6,236 profiles, 47,478 legal formations, the first lead audit and 431 more filings.
- The current snapshot incorporates the follow-up review on 24 December 2026 while retaining the original 23 December cutoff.

This is a public-source survey. Coverage varies substantially by region and source. Some matches are probable, and most follow-up leads still lack conclusive founding evidence. A listed office or portfolio country can differ from where the business began. The figures should not be used as a census or as regional startup formation rates.

See [source credits and reuse conditions](docs/DATA.md#credits-and-reuse) before redistributing the data. Some entries have noncommercial terms.
