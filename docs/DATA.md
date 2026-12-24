# Data guide

The release includes 57,020 rows. The ordering of the JSON Lines files and of the records within each file controls the default display order. Each line contains one JSON object. Read the files as UTF-8.

| Path | Records | Interpretation |
| --- | ---: | --- |
| `data/explore.jsonl` | 7,239 | Reported founding or establishment |
| `data/formations-01.jsonl` through `data/formations-05.jsonl` | 47,711 | Legal formation only, split every 10,000 records |
| `data/lead-review.jsonl` | 2,070 | Research decisions for the original 1,639 leads and 431 additional SEC filings |

## Inclusion and evidence

The search window is 23 December 2024 through 23 December 2026. A 2024 claim requires an exact date on or after the start. For 2025 and 2026, the atlas accepts reported year or month precision when an exact day is unavailable. A directory may use “established” to describe incorporation. Website metadata, public profiles and funding reports are source claims and can conflict.

The market comes from a published company base, portfolio country or registered office. Europe includes the UK and Switzerland. Türkiye is outside this grouping. Companies are assigned one market. Source identifiers, names normalized within a market, domains, legal identifiers and executive names help match records. Different businesses can share a name. For instance, the two US businesses named Origin describe different products and use different domains.

A securities sale, accelerator investment, startup recognition or funding round is insufficient by itself to infer a founding date. An issuer and an operating venture can have different names or legal histories. The review separates legal dates, in-window founding claims, already listed matches, out-of-window records and unresolved or conflicting dates. An earlier sale than the reported incorporation year is a conflict in the follow-up. A match on one officer, city or corporate name can be coincidental.

The follow-up combined 1,380 earlier SEC issuers, 104 Antler entries and 431 newer SEC issuers. All 1,915 went through automated comparisons. Candidate company web pages were available for 593. Historical comparisons used quarterly SEC records from Q2 2021 through Q3 2026. The Q4 sample covers selected filings indexed through 22 December 2026. Public records, press coverage, registered offices and first-party pages can be incomplete, stale or unavailable.

### Rechecking the 1,579 open leads

The review cohort is fixed to the 1,579 unresolved IDs in the preceding release. It contains 1,477 SEC issuers and 102 Antler companies. The comparison included historical issuer records, accelerator and startup directories, company websites and funding samples. Automated comparisons covered every row. Web evidence was available for only part of the queue. An unconfirmed company website can be a namesake or a different legal entity.

The master-index match checks that each original filing exists for the same CIK, date and type. Of the 560 additional SEC filings, 371 were Forms D or D/A from 258 issuers. Two issuers had a conflicting reported year. The remaining 256 appear under **Repeat SEC year**. Related documents and amendments do not independently establish when trading began. The incorporation-year comparison and the review outcome are separate fields.

New profiles in Explore came from the Government of Catalonia directory (285), explicit founding or establishment statements in Indian startup descriptions (216), a16z Speedrun (163), Entrepreneur First (75), company sites (17), PR TIMES (9), AI Startup Index (5), Startup SG (2), TechNode Global (1) and a crowdfunding business history (1). The 23 dated lead matches are included in these counts. Visible office locations, portfolio hubs and registered markets may differ. Dates are reported claims with the precision available in the source.

## Fields

Optional keys can be absent or have empty values. Read identifiers as strings. Dates and partial dates use ISO order. Keep year precision intact when converting to other formats.

| Keys | Meaning |
| --- | --- |
| `id`, `n`, `native`, `legal`, `product` | Stable profile ID, display name, original-language name, legal name and product or brand |
| `co`, `l` | Two-letter market code and listed locality |
| `y`, `exact`, `inc` | Display year, reported month or day when available, and legal date. On reviews, `y` can refer to a filing or investment record. |
| `s`, `u`, `w`, `ref` | Source code, source URL, company website and record reference |
| `d`, `original`, `k`, `t` | Description, original text when retained, industry and source tags |
| `people`, `status`, `im` | Publicly listed founders, status and optional embedded logo |
| `also` | Additional records in the order source code, URL, year, name and market code |
| `reg`, `reglabel`, `proof`, `proofname` | Secondary source and label, corroborating source and label. Possible matches are marked. |
| `form`, `lead` | Legal formation flag and research group. Lead 1 is the original review, lead 2 is the Q4 sample. |
| `added`, `again` | New to this company collection, and included in the 1,915-lead follow-up, respectively |
| `recheck`, `beforeRecheck`, `newPages` | Latest review membership, decision before this review, and number of distinct candidate page URLs with usable text. A candidate can be unrelated. |
| `filingCount`, `repeatCount`, `repeatYear` | Other EDGAR filings during the nine indexed quarters, number of additional Form D or D/A notices and comparison with the original year. Counts default to zero for rechecked issuers. |
| `filingLabel`, `filingRef` | Representative additional filing with the reported year and a link to the filing index. The evidence CSV lists all related accessions. |
| `review`, `previous`, `note`, `method`, `screen`, `looked` | Outcome, prior outcome, evidence narrative, type of evidence, checks performed and candidate web page count |
| `auditid`, `target`, `targetname`, `targetdate`, `targeturl` | A company links to its review by `auditid`. The review links back by `target` with a cached name, date and source. |
| `filed`, `sale`, `raised`, `prev`, `revenue`, `dateMismatch` | Filing date, first sale, reported amount sold in USD, former names, reported revenue band and sale-before-incorporation flag |

The HTML template includes the source dictionary and market mapping. Open **About the data** for the interactive source breakdown and attribution notes. CSV fields are expanded for readers and may be prefixed with an apostrophe for spreadsheet safety.

## Credits and reuse

The app cites the underlying company profiles, filing indexes, reports and datasets. Public accessibility does not imply unrestricted reuse. Check the terms of each source. No blanket licence is granted over the combined dataset.

- The [Startup Portfolios API](https://github.com/yigitmeteozcan/startups) supplied portfolio fields and comparison data. The [snapshot inventory](../research/portfolio-sources.csv) gives file hashes. Primary providers include the [Government of Catalonia, Barcelona & Catalonia Startup Hub](https://startupshub.catalonia.com/), [Entrepreneur First](https://www.joinef.com/portfolio/) and [a16z Speedrun](https://speedrun.a16z.com/companies). Dates and selected fields were normalized and linked to existing records. [Project license](../licenses/Startup-Portfolios-MIT.txt).
- The [AI Startup Index](https://github.com/aidandemo8/ai-startup-index) supplied selected YC fields including `year_founded`. Used under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), with filtering, field selection and normalization.
- Fliar Research’s [global](https://github.com/Busineessfree/global-startup-funding) and [India](https://github.com/Busineessfree/india-startup-funding) funding samples were used for comparison. Selected records were linked to company profiles under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).
- Some records use the [Open Company Database sample](https://www.kaggle.com/datasets/fliarbi/open-company-database) by Fliar Research, 2026. The atlas selects and reformats fields under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Preserve attribution and observe the noncommercial restriction.
- Indian registration and recognition comparisons use [Soham Chaudhari’s August 2026 dataset](https://www.kaggle.com/datasets/sohamchaudhari2004/india-dpiit-startups-geocoded-mca) drawn from Startup India, DPIIT and the Ministry of Corporate Affairs via data.gov.in under the Government Open Data License – India.
- Other sources include [SEC Form D](https://www.sec.gov/data-research/sec-markets-data/form-d-data-sets), Companies House, Innovate UK, Singapore ACRA, [YC-OSS](https://yc-oss.github.io/api/companies/all.json), accelerator portfolios and news publications. Each record retains a source link.
- The map uses [Natural Earth](https://www.naturalearthdata.com/) geometry. Inter and Manrope use the SIL Open Font License. The app embeds [pako](https://github.com/nodeca/pako) for decompression. See [notices](../licenses/). Logos and names belong to their respective owners.

The public editions omit one direct WhatsApp contact from a website field. Source caches, scraped pages, personal contact extracts, dependencies, local environment files and temporary logs are excluded.
