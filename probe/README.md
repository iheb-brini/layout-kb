# Probe set

60 fixed public pages, 10 in each of 6 categories. Every model is run on the same pages, so outputs can be compared at a glance (HANDOVER section 12). The pages have **no ground truth**: use them to look at outputs and to check that code runs, not to compute scores.

| Category | Pages | Source |
| --- | --- | --- |
| `paper` | scientific papers, one per field | arXiv, papers released under CC BY or CC0 |
| `report` | reports, one page each from 10 documents | US federal agencies |
| `form` | 6 blank forms, 4 filled-in historical invoices | IRS, GSA; Wikimedia Commons |
| `print` | old prints, about 1455 to 1890 | Wikimedia Commons |
| `handwriting` | manuscripts, letters, notebooks, a register | Wikimedia Commons (Wellcome, The Met, US National Archives, National Library of Israel) |
| `drawing` | 8 engineering record sheets, 2 patent drawings | Historic American Engineering Record and US National Archives, through Wikimedia Commons |

5 pages are in Arabic script (`print-07`, `print-08`, `handwriting-01` to `-03`). `form-08` mixes five languages, each in its own script.

## Files

- `pages/`: the 60 page images, JPEG, longest side at most 3000 px. Born-digital pages are rendered at 200 dpi.
- `pdf/`: the same page as a one-page PDF with its vector text, for the 26 born-digital pages (all papers and reports, 6 forms). Needed by E-B0-04. One PDF point is 200/72 image pixels.
- `manifest.csv`: one row per page: source, licence, title, attribution, date, language, layout features, page number in the source, checksums.
- `build_probe.py`: `check` verifies the files against the manifest. `build` shows exactly how the set was made.

```bash
python probe/build_probe.py check
```

## Rules

- The set is fixed. Do not swap pages: old runs would no longer be comparable.
- Every page is openly licensed or in the public domain; the licence is the one recorded by the source on the retrieval date. CC BY and CC BY-SA pages need the attribution in `manifest.csv` when they are shown. `form-10` is share-alike.
- US Government works are free of copyright in the United States; other countries may treat them differently.

## Limits

- Pages were chosen by hand for variety of layout, so the set does not represent any document population.
- The tax forms are blank. The only filled-in forms are old invoices and one register, because filled-in modern forms hold personal data.
- Images from Wikimedia Commons are its standard previews, up to 3840 px wide before scaling. `handwriting-06` is only 960 px wide and `print-03` 1280 px.
- The IRS forms and the EIA outlook are replaced at the same address every year or month. The copies here are the reference, not the links.
