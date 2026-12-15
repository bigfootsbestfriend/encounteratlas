# Ready-to-Post Copy: r/dataisbeautiful, Show HN, and r/datasets

All PNG images are rendered at 2x resolution in `design/commons/png/`. Zero pitching, zero hype, strictly factual.

---

## 1. r/dataisbeautiful (`[OC]` image post)

**Image to upload**: `design/commons/png/Project_Blue_Book_unidentified_share_by_year_1947-1969.png`
*(Backup option for a second post a week later: `Project_Blue_Book_case_files_by_US_state.png`)*

**Title:**
```text
[OC] Share of US Air Force UFO sightings left "unidentified" each year, 1947-1969 (Project Blue Book)
```

**Top-level comment (post immediately after submitting, required by r/dataisbeautiful rules):**
```text
**Source:** US Air Force "UFO Fact Sheet", table "Total UFO sightings, 1947 - 1969" (public domain US government record; Projects Sign, Grudge and Blue Book, 12,618 total sightings, 701 unidentified).

**Tool:** Generated directly as plain SVG with Python (standard library only), then rendered to PNG with headless Chromium.

**Context & open data:** The unexplained share peaked at 20.2% in 1952 (303 of 1,501 sightings) during the 1952 Washington, D.C. flap, then dropped steadily after the 1953 Robertson Panel and bottomed out at 0.7% (1 of 146) in 1969 right before the Air Force closed Project Blue Book.

I also parsed and geocoded all 10,622 National Archives Project Blue Book case files (NARA RG 341, series 597821) into an interactive map and free CSV/JSON download:
- Interactive map: https://encounteratlas.com/ufo/blue-book/
- Open CSV/JSON on GitHub (CC BY 4.0): https://github.com/bigfootsbestfriend/ufo-government-datasets
```

---

## 2. Hacker News (`Show HN` link post)

**URL to submit:**
```text
https://encounteratlas.com/ufo/blue-book/
```
*(Or submit the GitHub repo `https://github.com/bigfootsbestfriend/ufo-government-datasets` if you want a pure data/code angle.)*

**Title:**
```text
Show HN: I geocoded 10,622 National Archives Project Blue Book UFO case files
```

**First comment (post immediately after submitting):**
```text
Hi HN, I built an open, geocoded dataset and map of every Project Blue Book case file digitized by the US National Archives (Record Group 341, series 597821, 10,622 folders).

The NARA catalog only stores a typed folder title for each file (like "Fort Worth, Texas, July 1952"), with no structured date or coordinates. I parsed out the place names, states/countries, years and months, matched them against GeoNames, and kept a precision flag (`place`, `coords`, `region`, `country`, `none`) so anyone plotting point maps can filter out coarse matches. Every row links back to the original NARA catalog record and its first scanned page image.

A couple of patterns that jumped out once everything was mapped:
- Ohio leads all US states with 1,060 case files (Wright-Patterson AFB in Dayton was Blue Book HQ, so local reports and base-adjacent filings cluster heavily there), followed by California (794) and New York (595).
- Reports spike sharply in summer (August peaks at 1,178 dated files vs. 617 in December).
- In the Air Force's own annual summary table, the "unidentified" share peaked at 20.2% in 1952 and fell to 0.7% in 1969.

Everything (CSV + JSON, plus companion tables of 18 countries' official UFO programmes, 52 official file releases, and US congressional hearings) is CC BY 4.0 with no paywall or login:
- Datasets page: https://encounteratlas.com/datasets/
- GitHub repo: https://github.com/bigfootsbestfriend/ufo-government-datasets
- Zenodo DOI: https://doi.org/10.5281/zenodo.23643581

Happy to answer questions about the NARA parsing edge cases (illegible folder titles, military base names, Cold War country codes) or take corrections on bad geocodes.
```

---

## 3. r/datasets (text post, optional bonus)

**Title:**
```text
[Dataset] 10,622 geocoded Project Blue Book UFO case files from the US National Archives + 18 countries' official UFO programmes (CSV/JSON, CC BY 4.0)
```

**Body:**
```text
I put together a clean, open-licensed GitHub repo of official government UFO/UAP datasets (CSV and JSON, CC BY 4.0, no API key or scraping needed):

- **Project Blue Book case files (geocoded):** 10,622 folders from US National Archives RG 341 (series 597821) with parsed dates, GeoNames coordinates, precision flags, and direct links to each NARA catalog page and first scanned image.
- **Government UFO programmes worldwide:** 50+ official programmes across 18 countries from 1946 to today, with start/end years, status, agencies and primary sources.
- **Official UFO file releases:** 52 government document/report/video releases across 13 countries.
- **US congressional public UFO hearings (1966-2025):** 8 public House and Senate hearings with dates, committees, chairs and witness counts.

Links:
- GitHub: https://github.com/bigfootsbestfriend/ufo-government-datasets
- Interactive maps & docs: https://encounteratlas.com/datasets/
- Mirrors: also on Kaggle, Hugging Face, and Zenodo (DOI 10.5281/zenodo.23643581).
```
