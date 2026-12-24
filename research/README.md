# Research record

## Latest review

The [recheck](../VentureAtlas-Recheck.csv) covers every open lead in commit `c7223d2`. Each of the 1,477 SEC issuers and 102 Antler companies retained its original identifier. Previously closed decisions are unchanged. The cohort and individual filing links are auditable offline.

- The [EDGAR master indexes](https://www.sec.gov/Archives/edgar/full-index/) for Q4 2024 through Q4 2026, through 23 December 2026, contained 2,813,132 entries. All 1,477 original accessions matched their CIK, form and filing date. The [related filing table](related-filings.csv) lists 560 more accessions under the same CIKs. Use Profile ID to join it to the recheck. These are other filings, including amendments, and do not imply separate financings.
- The [Form D archives](https://www.sec.gov/data-research/sec-markets-data/form-d-data-sets) for Q1 2018 through Q3 2026 supplied 472,993 primary issuer records. Comparisons used issuer IDs, prior names, officers and location. Additional Q4 2026 Form D years came from filing XML. A match on an officer alone cannot establish corporate continuity. Older companies, affiliated entities and investment vehicles can share officers.
- [Startup Portfolios API files](portfolio-sources.csv) covered 32,785 entries across 41 lists. Company and former names, domains and available founders were compared with existing records. Program years were excluded as founding evidence. Entrepreneur First uses its Founded label, Speedrun uses its foundedYear field and Catalonia uses the directory’s founding field. Overlapping portfolio records are common.
- The [AI Startup Index](https://github.com/aidandemo8/ai-startup-index/blob/main/data/companies.json) comparison covered 6,396 records. Funding comparisons used 20,227 global and 5,006 Indian sample rows from Fliar Research. See the [credits and terms](../docs/DATA.md#credits-and-reuse).
- Site checks yielded 1,917 distinct lead and candidate URL pairs across 745 leads. Unavailable sites and candidate sites for other businesses were common. Explicit history, company metadata and prospectuses supplied date claims. A product site identifying a matching legal entity can support a probable link to an issuer in Formations. A separate date claim is needed to move to Explore.
- Registration dates were retained when descriptions independently stated an establishment date. Nine Indian descriptions gave a month or day differing from the registration date in the same year. The profiles display both.

### Verify the evidence

Run the following from the repository root. The first command checks local links, counts and comparisons. The second checks the exact review cohort and all unchanged decisions against the earlier commit, which requires local Git history.

```sh
python3 research/verify_review.py
python3 research/verify_review.py --baseline
```

To repeat the EDGAR match, save the nine SEC full-index master.idx files as `2024q4`, `2025q1` through `2025q4` and `2026q1` through `2026q4` in one directory. Run `python3 research/verify_review.py --indexes /path/to/indexes`. The check filters by the snapshot cutoff. Updated indexes can reflect later corrections. The release was checked against the downloaded indexes. These tests verify the recorded evidence and links between records. They do not refetch web pages or establish the truth of company claims.

## Historical research

[SEC checks](sec-checks.csv) contains one row per issuer for the 1,443 Form D leads in the original review and the 431 additional filings. Join it to `data/lead-review.jsonl` using the profile ID. The filing URL identifies the source inspected.

Eleven checks were recorded per issuer. Both groups were checked for the CIK, name, incorporation year, corporate form, live status, filing type, pooled fund flag, business combination flag, positive sales and industry. Quarterly records were additionally checked for filing date. The newer XML records were checked for first sale date and the exact amount sold. A blank cell indicates a check outside that batch. Passing these checks verifies filing fields only. It cannot establish that the issuer is a new startup.

[Research source archive](research-source.zip) preserves 176 historical Python scripts and 13 supporting files. The [file inventory](inventory.txt) lists SHA-256 digests and paths inside the archive.

| Area | Historical files |
| --- | --- |
| Original collection and matching | `parse.py`, `make.py`, `c_yc.py`, `c_sg.py`, `c_ind.py`, `korean.py` |
| Subsequent registration and date comparisons | `expand/core.py`, `expand/assemble.py`, `expand/audit.py`, `expand/verify.py`, `expand/dv.py` |
| Additional news and company research | `expand/geoadd.py`, `expand/dreview.py`, `expand/peoplepass.py`, `expand/identity.py` |
| Follow-up decisions and consolidation | `expand/rdeep.py`, `expand/dmerge.py`, `expand/enrich.py` |
| Earlier page and validation work | `index.in`, `expand/build.py`, `expand/builddeep.py`, `expand/qa2.py`, `expand/released.py` |

Use this archive to inspect historical decisions. Several scripts depend on temporary source files or specific working directories, and some start network operations or write files on import. The archive omits the local cleanup script. Its HTTP user agent has been simplified for distribution. To reproduce the released app offline, use [the supported build](../README.md#build-and-verify) with the included normalized records. These checks do not rerun the original data collection.
