# GWO Multi-Threshold Image Segmentation

Multi-threshold grayscale image segmentation using the Gray Wolf Optimizer (GWO) to maximise Otsu's between-class variance. Image Processing course project (DMET 1001, German University in Cairo, Spring 2026).

## Overview

Otsu's method picks thresholds that maximise the between-class variance of the grey-level histogram. With one threshold an exhaustive search over 256 levels is trivial, but the search space grows quickly with the number of thresholds k. This project uses GWO, a population-based metaheuristic, to find the thresholds for k = 2 to 6 and then selects k from the variance-versus-k curve.

## Key features

- **Otsu fitness function:** histogram and global mean are computed once; thresholds are sorted, clipped and deduplicated before scoring.
- **GWO search** over threshold vectors, with convergence tracked per run.
- **`segment_image`:** applies a fixed threshold set to any grayscale image, with three output modes: class `mean`, `midpoint`, or `random_rgb` (for checking region cohesiveness).
- **Choosing k:** sigma^2_B is plotted against k and k is picked where the gain per extra threshold drops off.
- **Report** with convergence plots, k sweeps and segmentation grids for three test images.

## Results (image 1)

| k | thresholds | between-class variance |
| --- | --- | ---: |
| 2 | 123, 202 | 4141.43 |
| 3 | 98, 159, 214 | 4316.97 |
| **4** | **84, 130, 176, 222** | **4396.16** |
| 5 | 73, 111, 148, 186, 226 | 4435.05 |
| 6 | 61, 96, 124, 158, 189, 225 | 4453.10 |

The largest gains come between k = 2 and k = 4; beyond that each added threshold gives little. k = 4 separates background, mid-grey body, bright midtones and highlights into contiguous regions.

## Stack

Python, NumPy, Jupyter notebook; report written in Markdown and rendered to PDF.

## Repository contents

| Path | Description |
| --- | --- |
| `Assignment_3.ipynb` | Executed notebook with the full implementation and outputs |
| `Assignment_3_Report.pdf` / `.md` | Written report |
| `figures/` | Plots used in the report |
| `images/` | The three test images |

## Run locally

```bash
pip install numpy matplotlib jupyter   # plus any imaging library imported in the first notebook cells
jupyter notebook Assignment_3.ipynb
```
