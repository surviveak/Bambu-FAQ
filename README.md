# 3D Printing Knowledge Base

Notes, FAQs and technique guides for 3D design and printing, mostly on Bambu Lab printers.

**[📇 Full index of every document and FAQ question →](INDEX.md)**

## FAQs

Quick answers on the Bambu Lab H2C, AMS, Bambu Studio, materials and more. [All FAQ topics →](bambu-faq/README.md)

<!-- FAQ:START -->
| Topic | Entries |
|---|---|
| [H2C & Vortek](bambu-faq/h2c-vortek.md) | 10 |
| [AMS, FTS & filament routing](bambu-faq/ams-routing.md) | 10 |
| [Bambu Studio & model editing](bambu-faq/bambu-studio.md) | 16 |
| [Filaments & materials](bambu-faq/materials.md) | 13 |
| [TPU & flexible filament](bambu-faq/tpu.md) | 6 |
| [Profiles & calibration](bambu-faq/profiles-calibration.md) | 13 |
| [Supports](bambu-faq/supports.md) | 3 |
| [Maintenance & troubleshooting](bambu-faq/maintenance.md) | 7 |
| [Speed & optimization](bambu-faq/speed-optimization.md) | 8 |
| [Accessories & hardware](bambu-faq/accessories.md) | 6 |
<!-- FAQ:END -->

## Sections

| Section | What's in it |
|---|---|
| [Bambu FAQ](bambu-faq/README.md) | Q&A for the Bambu Lab H2C, Vortek, AMS/FTS, Bambu Studio, materials and maintenance. |
| [Techniques](techniques/README.md) | One guide per technique or problem, with original diagrams and animations. |
| [Sources](sources/README.md) | Timestamped notes on the videos and articles the guides are built from. |
| [Templates](templates/) | Starting points for new technique guides and source notes. |
| [Index](INDEX.md) | Every guide, FAQ question and source on one page. |

## Layout

```
bambu-faq/                 FAQ pages, grouped by topic
techniques/
  <category>/
    <technique>/
      README.md            the guide
      images/              diagrams, renders, animations for this guide
sources/
  instagram/               YYYY-MM-DD-<creator>-<topic>.md
  youtube/, web/, ...      added as needed
templates/
scripts/build_index.py     rebuilds INDEX.md
INDEX.md                   generated, don't edit by hand
```

## Conventions

- **File names:** lowercase, hyphens, no spaces (`elephant-foot`, not `Elephant Foot`).
- **Technique categories:** `print-quality`, `slicer-settings`, `materials`, `design-for-printing`, `finishing`, `modeling`, `texturing-rendering`. Add a new one only when several guides need it.
- **Sources stay paraphrased:** source notes summarize and credit the creator with a link. They are not verbatim transcripts.
- **Each guide links its sources,** and each source note links back to the guides built from it.
- **After adding or renaming a doc,** run `python3 scripts/build_index.py` to rebuild the index.
- **Settings are starting points.** Note the printer, slicer version and material where they matter.

## Contributing

Corrections and additions are welcome through GitHub issues or pull requests.
