# 3D Printing Knowledge Base

Notes, FAQs and technique guides for 3D design and printing, mostly on Bambu Lab printers.

## Sections

| Section | What's in it |
|---|---|
| [Bambu FAQ](bambu-faq/README.md) | Q&A for the Bambu Lab H2C, Vortek, AMS/FTS, Bambu Studio, materials and maintenance. |
| [Techniques](techniques/README.md) | One guide per technique or problem, with original diagrams and animations. |
| [Sources](sources/README.md) | Timestamped notes on the videos and articles the guides are built from. |
| [Templates](templates/) | Starting points for new technique guides and source notes. |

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
```

## Conventions

- **File names:** lowercase, hyphens, no spaces (`elephant-foot`, not `Elephant Foot`).
- **Technique categories:** `print-quality`, `slicer-settings`, `materials`, `design-for-printing`, `modeling`, `texturing-rendering`. Add a new one only when several guides need it.
- **Sources stay paraphrased:** source notes summarize and credit the creator with a link. They are not verbatim transcripts.
- **Each guide links its sources,** and each source note links back to the guides built from it.
- **Settings are starting points.** Note the printer, slicer version and material where they matter.

## Contributing

Corrections and additions are welcome through GitHub issues or pull requests.
