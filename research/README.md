# Research record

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
