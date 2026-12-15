# Uploading the Blue Book chart to Wikimedia Commons

File: `Project_Blue_Book_UFO_sightings_by_year_1947-1969.svg` (made by `blue_book_chart.py`).
Commons had no chart of these figures as of 2026-10-24.

1. Sign in (or create a free account) at https://commons.wikimedia.org and open Special:UploadWizard.
2. Upload the SVG. Choose "This file is my own work" and the licence **CC BY-SA 4.0**.
3. Paste this as the description (the wizard also accepts it in "Source" if you pick "Provide wikitext"):

```
=={{int:filedesc}}==
{{Information
|description={{en|1=Bar chart of UFO sightings reported to the United States Air Force each year from 1947 to 1969 (Projects Sign, Grudge and Blue Book), split into explained and unidentified. 12,618 sightings in total, 701 unidentified.}}
|date=2026-10-24
|source={{own}}. Data: US Air Force, "UFO Fact Sheet", table "Total UFO sightings, 1947 - 1969" ([[:File:UFO fact sheet.pdf]]), a public domain US government work.
|author=Mike Johnston ([https://encounteratlas.com/ufo/blue-book/ Encounter Atlas])
}}
=={{int:license-header}}==
{{self|cc-by-sa-4.0}}
[[Category:Project Blue Book]]
[[Category:UFOs]]
[[Category:Bar charts]]
```

4. Do NOT add the chart to Wikipedia articles yourself (conflict of interest). Editors browsing
   Category:Project Blue Book find it; optionally leave one note on Talk:Project Blue Book saying the chart exists
   and that you made it.

---

# Second chart: official UFO programmes by country

File: `Official_UFO_programmes_by_country.svg` (made by `programs_chart.py` from data/ufo_programs.json; re-run it when the
programmes page changes). Upload the same way (own work, CC BY-SA 4.0) with:

```
=={{int:filedesc}}==
{{Information
|description={{en|1=Timeline of official government programmes, studies and standing reporting systems for UFO/UAP reports, by country, from the 1946 Swedish ghost rocket committee to the present (United States, Canada, United Kingdom, France, Spain, Italy, Belgium, Denmark, Sweden, USSR, Brazil, Chile, Argentina, Peru, Uruguay, Australia, New Zealand and Japan).}}
|date=2026-10-24
|source={{own}}. Dates from each programme's official records, listed with links at https://encounteratlas.com/ufo/programs/
|author=Mike Johnston ([https://encounteratlas.com/ufo/programs/ Encounter Atlas])
}}
=={{int:license-header}}==
{{self|cc-by-sa-4.0}}
[[Category:UFOs]]
[[Category:Project Blue Book]]
[[Category:Timelines]]
```

Wikipedia's "List of investigations of UFOs by governments" only covers 7 countries; this chart and the programmes page cover 18.
Don't edit that article yourself: if you want, leave one note on its Talk page (disclosing you run Encounter Atlas) pointing to the
chart on Commons. Editors decide.

---

# Third chart: Project Blue Book case files by month

File: `Project_Blue_Book_case_files_by_month.svg` (made by `blue_book_months_chart.py` from `data/bluebook.json`).

```
=={{int:filedesc}}==
{{Information
|description={{en|1=Bar chart of Project Blue Book US Air Force case files by calendar month (January to December), covering 10,158 dated files out of 10,622 mapped from National Archives microfilm. Files peak in August (1,178) and July (1,143) and reach their lowest count in December (617).}}
|date=2026-12-15
|source={{own}}. Data: US National Archives (NARA) Project Blue Book microfilm, indexed at https://encounteratlas.com/ufo/blue-book/
|author=Mike Johnston ([https://encounteratlas.com/ufo/blue-book/ Encounter Atlas])
}}
=={{int:license-header}}==
{{self|cc-by-sa-4.0}}
[[Category:Project Blue Book]]
[[Category:UFOs]]
[[Category:Bar charts]]
```

---

# Fourth chart: Project Blue Book case files by US state

File: `Project_Blue_Book_case_files_by_US_state.svg` (made by `blue_book_states_chart.py` from `data/bluebook.json`).

```
=={{int:filedesc}}==
{{Information
|description={{en|1=Horizontal bar chart of 8,599 mapped Project Blue Book US Air Force case files across 51 US jurisdictions (50 states and the District of Columbia), ordered by count. Led by Ohio (1,060), California (794) and New York (595), with Rhode Island lowest (5).}}
|date=2026-12-15
|source={{own}}. Data: US National Archives (NARA) Project Blue Book microfilm, mapped at https://encounteratlas.com/ufo/blue-book/
|author=Mike Johnston ([https://encounteratlas.com/ufo/blue-book/ Encounter Atlas])
}}
=={{int:license-header}}==
{{self|cc-by-sa-4.0}}
[[Category:Project Blue Book]]
[[Category:UFOs]]
[[Category:Bar charts]]
```

---

# Fifth chart: Project Blue Book unidentified share by year (1947 to 1969)

File: `Project_Blue_Book_unidentified_share_by_year_1947-1969.svg` (made by `blue_book_unidentified_share_chart.py` from the US Air Force fact sheet table).

```
=={{int:filedesc}}==
{{Information
|description={{en|1=Bar chart showing the percentage of UFO sightings reported to the United States Air Force left unidentified each year from 1947 to 1969 (Projects Sign, Grudge and Blue Book). Across 12,618 total sightings, 701 were left unidentified (5.6% overall), peaking at 20.2% in 1952 (303 of 1,501) and falling to 0.7% in 1969 (1 of 146).}}
|date=2026-12-15
|source={{own}}. Data: US Air Force "UFO Fact Sheet", table "Total UFO sightings, 1947 - 1969" ([[:File:UFO fact sheet.pdf]]), summarised at https://encounteratlas.com/ufo/blue-book/
|author=Mike Johnston ([https://encounteratlas.com/ufo/blue-book/ Encounter Atlas])
}}
=={{int:license-header}}==
{{self|cc-by-sa-4.0}}
[[Category:Project Blue Book]]
[[Category:UFOs]]
[[Category:Bar charts]]
```

---

# Sixth chart: Canadian UFO Survey reports by year (1989 to 2025)

File: `Canadian_UFO_Survey_reports_by_year_1989-2025.svg` (made by `canada_ufo_chart.py` from `data/ufo_cases_canada.json`).

```
=={{int:filedesc}}==
{{Information
|description={{en|1=Stacked bar chart of 17,170 UFO sightings recorded by the Canadian UFO Survey over 37 years (1989 to 2025), highlighting the 1,699 reports classified as unexplained (9.9%). Annual totals peaked at 1,402 in 2012 and were lowest at 150 in 1989.}}
|date=2026-12-15
|source={{own}}. Data: Canadian UFO Survey (Ufology Research), indexed at https://encounteratlas.com/ufo/canada/
|author=Mike Johnston ([https://encounteratlas.com/ufo/canada/ Encounter Atlas])
}}
=={{int:license-header}}==
{{self|cc-by-sa-4.0}}
[[Category:UFOs]]
[[Category:UFOs in Canada]]
[[Category:Bar charts]]
```

---

# Seventh chart: US congressional public UFO hearings (1966 to 2025)

File: `US_congressional_UFO_hearings_1966-2025.svg` (made by `us_hearings_chart.py` from `data/on_the_record.json`).

```
=={{int:filedesc}}==
{{Information
|description={{en|1=Timeline of the 8 public United States congressional hearings on UFOs and UAPs from 1966 to 2025 (6 House hearings and 2 Senate hearings), showing the 54-year gap between the 1968 House Science and Astronautics symposium and the 2022 House Intelligence subcommittee hearing.}}
|date=2026-12-15
|source={{own}}. Data: Official US congressional hearing records, catalogued at https://encounteratlas.com/ufo/hearings/
|author=Mike Johnston ([https://encounteratlas.com/ufo/hearings/ Encounter Atlas])
}}
=={{int:license-header}}==
{{self|cc-by-sa-4.0}}
[[Category:UFOs]]
[[Category:United States Congress]]
[[Category:Timelines]]
```

---

# Eighth chart: official government UFO file releases by country

File: `Official_UFO_file_releases_by_country.svg` (made by `ufo_releases_chart.py` from `data/ufo_releases.json`).

```
=={{int:filedesc}}==
{{Information
|description={{en|1=Horizontal bar chart of 52 official government UFO document and media releases across 13 countries, led by the United States (37), the United Kingdom (3) and Canada (2), with 10 additional countries recording 1 release each.}}
|date=2026-12-15
|source={{own}}. Data: Official government archives and agencies, listed at https://encounteratlas.com/ufo/releases/
|author=Mike Johnston ([https://encounteratlas.com/ufo/releases/ Encounter Atlas])
}}
=={{int:license-header}}==
{{self|cc-by-sa-4.0}}
[[Category:UFOs]]
[[Category:Bar charts]]
```

---

Reminder: do not add any of these charts to Wikipedia articles ourselves (conflict of interest). Upload them to Wikimedia Commons in the relevant categories; if appropriate, leave a brief, disclosed note on an article's Talk page and let independent editors decide whether to use them.
