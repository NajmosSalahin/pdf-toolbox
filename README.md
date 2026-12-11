# pdf-toolbox

Cloud PDF + LaTeX jobs on GitHub Actions. Nothing runs on your machine — commit a file,
trigger a workflow, download the artifact. You only need the `gh` CLI.

## Jobs

| Workflow | Does | Installs on the runner |
|---|---|---|
| [`ocr.yml`](.github/workflows/ocr.yml) | Searchable PDF + plain text from scanned PDFs | `ocrmypdf`, `tesseract-ocr`, `ghostscript`, `poppler-utils` |
| [`texlive.yml`](.github/workflows/texlive.yml) | Compiles `.tex` with full TeX Live | `texlive-latex-extra`, `texlive-fonts-recommended`, `texlive-science`, `latexmk` |
| [`pdf2docx.yml`](.github/workflows/pdf2docx.yml) | PDF → editable Word | `pdf2docx` |
| [`compress.yml`](.github/workflows/compress.yml) | Shrinks raster-heavy PDFs | `ghostscript` |

## Usage

```powershell
# 1. put your file under in/ and push
Copy-Item .\mydoc.pdf in\mydoc.pdf
git add in/mydoc.pdf; git commit -m "add input"; git push

# 2. run a job
gh workflow run ocr.yml -f file=in/mydoc.pdf

# 3. wait, then collect the result
gh run watch
gh run download --name ocr-out -D out
```

Or use the **Actions** tab → pick a workflow → *Run workflow* → type the path.

## Verified runs

Each workflow has been exercised end to end on the committed samples.

| Job | Input | Result |
|---|---|---|
| OCR | `in/sample.pdf` (image-only, no text layer) | text recovered exactly: `GITHUB ACTIONS OCR TEST / Line two: 42 apples and 7 oranges. / The quick brown fox...` |
| TeX Live | `in/sample.tex` | `sample.pdf`, 51,989 bytes, sections + table + math intact |
| Compress | `in/sample_scan.pdf` (3 pages, 300 dpi JPEG) | 6,904,387 → 264,625 bytes (**−96%**), 3 pages preserved |
| PDF → DOCX | `in/sample_text.pdf` | `converted.docx`, 37,578 bytes, text and table present |

## Caveats

- **Compression only helps raster content.** Ghostscript cannot shrink a small text PDF —
  on `in/sample.pdf` it *grew* the file (62.8 KB → 73.0 KB), because the object overhead
  exceeds any saving. The workflow prints a warning when the output is not smaller.
- **Artifacts expire after 90 days** and cap at 2 GB. GitHub is not storage.
- **Standard runners on public repos consume no Actions minutes.** Fork PRs require
  maintainer approval before workflows run, so strangers cannot burn your compute.
- Runners still warn that `actions/checkout@v4` and `actions/upload-artifact@v4` target
  Node 20; they are being forced onto Node 24 automatically, so it is cosmetic.

## Privacy

This repo is public. Anything committed here is public, indexed, and mirrored by forks and
the GH Archive — deleting it later does not undo that. Keep confidential documents in a
private repo that calls these workflows via `uses:`

```yaml
jobs:
  ocr:
    uses: NajmosSalahin/pdf-toolbox/.github/workflows/ocr.yml@main
    with:
      file: in/confidential.pdf
```

## Samples

`tools/gen_sample.py` regenerates the test inputs (needs `reportlab`, `pypdfium2`, `Pillow`):

- `in/sample.pdf` — one page, image only, used to prove OCR is actually doing OCR
- `in/sample_scan.pdf` — three 300 dpi JPEG pages, used to prove compression works
- `in/sample_text.pdf` — text PDF produced by the TeX Live job
