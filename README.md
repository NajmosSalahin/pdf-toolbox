# pdf-toolbox

Cloud PDF + LaTeX jobs on GitHub Actions. Nothing runs on your machine — push a file,
trigger a workflow, download the artifact.

## Jobs

| Workflow | What it does | Base |
|---|---|---|
| `ocr.yml` | Searchable PDF + text from scanned PDFs (`ocrmypdf`) | ubuntu-latest |
| `texlive.yml` | Compiles `.tex` with full TeX Live (`latexmk`) | ubuntu-latest |
| `pdf2docx.yml` | PDF → editable Word (`pdf2docx`) | ubuntu-latest |
| `compress.yml` | Shrinks PDFs (`ghostscript` presets) | ubuntu-latest |

## Usage

```powershell
# put your file in in/ and commit it
git add in/mydoc.pdf; git commit -m "add input"; git push

# run a job
gh workflow run ocr.yml -f file=in/mydoc.pdf
gh run watch
gh run download --name ocr-out -D out
```

Or use the Actions tab in the browser: *Run workflow* → fill in the path.

## Notes

- Inputs live in `in/`, outputs are uploaded as artifacts (90-day retention, 2 GB cap).
- Standard runners on public repos do not consume Actions minutes.
- Fork PRs need maintainer approval before workflows run, so strangers cannot burn compute.
- `tools/gen_sample.py` regenerates `in/sample.pdf`, an image-only PDF used to test OCR.

## Privacy

This repo is public. Anything committed here is public, and mirrored by forks and the
GH Archive. Keep confidential documents out of it — use a private repo that calls these
workflows if you ever need that.
