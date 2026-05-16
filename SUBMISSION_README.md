# Submission package - IP26_Assignment3.zip

> **Note:** This assignment is being submitted as a **solo entry** (1 team member: Kareem Ahmed Khaled, 52-0892, tutorial 9, TA: Ramez).

This README accompanies the assignment zip. Read it once before submitting.

## What's inside the zip

| Path | Description |
|------|-------------|
| `Assignment_3.ipynb` | The executed notebook (outputs visible). All experiments and figures are reproduced inside it. |
| `Assignment_3_Report.pdf` | The written report (auto-rendered from `Assignment_3_Report.md`). |
| `Assignment_3_Report.md` | Source markdown for the report. |
| `figures/` | All PNG figures referenced by the report. |
| `images/` | The three source images (image1.png, image2.jpeg, image3.jpeg) used by the notebook. |
| `team.txt` | Team member name + GUC ID (solo submission). |
| `SUBMISSION_README.md` | This file. |

## Before you submit

1. **Paste the shared notebook link** into `Assignment_3_Report.md` (top of the file, "Shared notebook link" placeholder) and re-export the PDF if you changed the markdown. The assignment brief requires both the `.ipynb` and a shared link.
2. If you changed the report, rebuild the zip:
   ```bash
   cd "/path/to/assingment3"
   rm -f IP26_Assignment3.zip
   zip -r IP26_Assignment3.zip \
       Assignment_3.ipynb \
       Assignment_3_Report.pdf \
       Assignment_3_Report.md \
       figures images team.txt SUBMISSION_README.md
   ```
3. **Filename must be exactly `IP26_Assignment3.zip`** (per the brief).
4. Submit via the Google Form linked in the brief: <https://forms.gle/y4Dg6Pt75bR5T4kFA>

## Reproducing the notebook from scratch

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install numpy opencv-python matplotlib gdown jupyter nbconvert markdown2 xhtml2pdf
# (the images/ folder is already included; re-download with gdown if needed)
jupyter nbconvert --to notebook --execute --inplace Assignment_3.ipynb \
    --ExecutePreprocessor.timeout=1200
python _build_pdf.py    # optional: rebuild the PDF from the markdown
```

End-to-end runtime is well under 5 minutes on a typical laptop.

## Notes on the implementation

* The notebook uses `n_agents = 20` and `max_iter = 60` for GWO — modest but reliable settings that give consistent thresholds across reruns.
* `segment_image` (the required helper) supports three colouring modes: `mean` (conventional), `random_rgb`, and `midpoint`.
* The optimal *k* per image is decided automatically by an elbow heuristic over σ²B, double-checked visually using the random-RGB output.
