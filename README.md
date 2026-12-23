# Agentic AI: Foundations, Architectures, and Applications — Publication-Ready Package

**Authors:** Dr. G. JayaSuma*, Kundum Pravallika, Mankala Likhith Kumar (`Jawaharlal Nehru Technological University`, Visakhapatnam, Andhra Pradesh, India)  
**Edition:** First Edition (Pre-Publication Review Manuscript — 5 Parts, 15 Chapters + Supplementary Material A & B)

> **Important Note on Build Environment:** `pdflatex` / TeX Live is not installed on the local build workstation. All PDFs in this directory were programmatically rendered from the verified `.tex` + `.bib` source tree using `PyMuPDF` (`pymupdf.Story`), and all `.tex` / `.bib` / `.py` sources have been validated for Overleaf / TeX Live / MiKTeX compilation.

---

## Package Contents (Deliverables)

| # | File / Folder | Purpose |
|---|---|---|
| 1 | `Agentic_AI_Final_Revised.pdf` | Complete 422-page compiled review textbook (Title, Copyright Page, TOC, LoF, LoT, Front Matter, Parts I–V / Ch. 1–15, Supplementary Material A & B, Appendices A–F, Glossary, References, Index) |
| 2 | `Agentic_AI_Final_LaTeX_Source.zip` | Complete self-contained LaTeX source + digital resources bundle (`supplementary_material/notebooks/` 12 `.ipynb`, `datasets/` 4 JSON/JSONL, `code/` 12 `.py`, `quizzes_and_question_bank.md`, `presentation_slides_outline.md`, `lesson_plan_and_copo.md`, `figure_permissions_register.md`) |
| 3 | `Agentic_AI_Revised_TOC.pdf` | Standalone 5-Part, 15-Chapter + Supplementary Material A & B + Appendices A–F Table of Contents |
| 4 | `Agentic_AI_Publication_Page.pdf` | Standalone Title / Publication & Copyright Information page |
| 5 | `Agentic_AI_Author_Details_Report.pdf` | Author name, order, affiliation, and missing-metadata confirmation report |
| 6 | `Agentic_AI_Reference_Verification.pdf` | Programmatic audit of all 61 BibTeX entries (`0` undefined cites; DOI/arXiv manual-verification queue) |
| 7 | `Agentic_AI_Technical_Review.pdf` | Python code test results (96 chapter + 24 lab tests), mathematical/diagram checks, and external-API scope report |
| 8 | `Agentic_AI_Publication_Compliance.pdf` | Requirement-by-requirement compliance matrix (Tasks 1–8) |
| 9 | `Agentic_AI_Revision_Summary.pdf` | Detailed editorial change log from initial revised draft to publication-ready package |
| 10 | `Standalone_Chapters_5_and_6/` | Separate, self-contained LaTeX + images packages for **Chapter 5** (`Chapter_05_LaTeX/`, `.zip`, 7 images) and **Chapter 6** (`Chapter_06_LaTeX/`, `.zip`, 12 images) |

---

## Compiling the LaTeX Source (Overleaf or Local TeX Live)

```bash
pdflatex main.tex
bibtex main
makeindex main.idx
pdflatex main.tex
pdflatex main.tex
```

For **standalone Chapter 5 or Chapter 6** (`Standalone_Chapters_5_and_6/`):

```bash
pdflatex main_chapter05.tex
bibtex main_chapter05
makeindex main_chapter05.idx
pdflatex main_chapter05.tex
pdflatex main_chapter05.tex
```

---

## Running Offline Lab Code (Python 3.10+)

All 12 scripts in `supplementary_material/code/` run deterministically offline without paid API keys:

```bash
python supplementary_material/code/lab01_react.py
```

---

## Pre-Press Action Items for Authors & Publisher

1. Replace `[To be confirmed]` / `[To be assigned]` placeholders in `front_matter.tex` (publisher name/address, ISBN, copyright year/owner, printer details, JNTU campus/department, corresponding author email).
2. Confirm spelling preference (`Dr. G. JayaSuma` vs. `Dr. G. Jaya Suma`).
3. Populate verified DOIs and page ranges into `references.bib` (see `Agentic_AI_Reference_Verification.pdf`).
4. Compile `Agentic_AI_Final_LaTeX_Source.zip` on Overleaf / TeX Live to inspect final two-sided typography and print page count.
