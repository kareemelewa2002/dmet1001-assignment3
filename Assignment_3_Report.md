# DMET 1001 — Image Processing — Assignment 3

## Multi-Threshold Image Segmentation with Gray Wolf Optimizer + Otsu's Between-Class Variance

**Course:** DMET 1001 — Image Processing  
**Term:** Spring 2026  
**Due:** 19 May 2026  

**Team members:** see `team.txt` (please fill in real names and GUC IDs before submission).

**Shared notebook link:** `<PASTE GOOGLE DRIVE / GOOGLE COLAB SHARE LINK HERE BEFORE SUBMITTING>`

---

## 1. Problem statement

For a grayscale image the goal is to decide both *how many* thresholds to use and *where to place them* so that the resulting segmentation separates meaningful regions of the image. Otsu's classical formulation chooses thresholds that maximise the **between-class variance** of the grey-level histogram:

```
σ²B(t₁, …, t_k) = Σⱼ ωⱼ · (μⱼ − μ_T)²
```

where `ωⱼ` is the probability mass of class *j*, `μⱼ` its mean grey level and `μ_T` the global mean of the image. For a single threshold an exhaustive search over 256 values is trivial; for *k* thresholds the search space grows as roughly `C(255, k)`, so we use the **Gray Wolf Optimizer (GWO)** — a swarm meta-heuristic — to find good thresholds without enumerating every combination.

---

## 2. Implementation overview

The notebook `Assignment_3.ipynb` contains the full implementation. The pieces relevant to this report are summarised below.

### 2.1 Required helper — `segment_image`

```python
segment_image(image: np.ndarray,
              thresholds: Sequence[int],
              mode: str = 'mean',         # 'mean' | 'random_rgb' | 'midpoint'
              rng_seed: int | None = None) -> np.ndarray
```

* Accepts any grayscale image and a *fixed* set of thresholds (any order, possibly duplicated — they are sorted, clipped to `[1, 255]` and deduplicated internally).
* Returns either an `HxW uint8` segmented image (for `'mean'` and `'midpoint'`) or an `HxWx3 uint8` array (for `'random_rgb'`).
* Edge thresholds `0` and `256` are prepended/appended internally so the smallest and largest grey levels are always covered.

### 2.2 Otsu fitness function

* Computes the 256-bin histogram once.
* Pre-computes the global mean `μ_T` once (the starter notebook recomputed `np.mean(image)` on every loop iteration).
* Clips and deduplicates thresholds, then uses histogram slices `hist[lo:hi]` to derive each class's probability and mean.

### 2.3 Gray Wolf Optimizer (GWO)

* Positions are kept as `float64` and only cast to integer thresholds *just-in-time* inside `evaluate()`. This was the most important fix vs. the starter, which stored positions as `uint8` and lost sub-unit updates.
* `α`, `β`, `δ` initialised with `score = −∞` so the very first wolf properly becomes the alpha.
* Position updates are vectorised across the pack for speed.
* The coefficient `a` decays linearly from `2 → 0` to interpolate between exploration and exploitation.
* The best score per iteration is recorded, giving a clean convergence curve.

Default parameters used in the report: `n_agents = 20`, `max_iter = 60`, `bounds = (1, 255)`. These keep the notebook re-runnable in well under a minute per image while producing stable thresholds.

### 2.4 Experiment driver

* `run_experiment(image, k, n_agents, max_iter, seed)` runs GWO+Otsu for one *k* and returns the thresholds, σ²B score, and the convergence history.
* `sweep_k(image, k_values=(2, 3, 4, 5, 6))` runs the same for every *k* of interest and tabulates the results.

---

## 3. Per-image results

The same protocol is used for every image:

1. Load as grayscale, plot it and its histogram.
2. Run GWO+Otsu for `k ∈ {2, 3, 4, 5, 6}`.
3. Plot σ²B vs *k*, the per-*k* convergence curves, and a grid of mean-coloured segmentations.
4. Choose the optimal *k* via the elbow heuristic (described in §4) and render the chosen segmentation in both the conventional mean-colour and the random-RGB style.

The exact numerical results below come from the executed notebook (the same values are visible in the notebook output cells).

### 3.1 Image 1

![Input and histogram](figures/image1_input.png)

| k | thresholds | σ²B |
|---|------------|----:|
| 2 | [123, 202] | 4141.43 |
| 3 | [98, 159, 214] | 4316.97 |
| 4 | **[84, 130, 176, 222]** | **4396.16** |
| 5 | [73, 111, 148, 186, 226] | 4435.05 |
| 6 | [61, 96, 124, 158, 189, 225] | 4453.10 |

![σ²B vs k](figures/image1_score_vs_k.png)

![GWO convergence](figures/image1_convergence.png)

![All-k segmentation grid](figures/image1_k_sweep.png)

The σ²B vs *k* curve has its sharpest slope between `k=2` and `k=4`, after which the gain per added threshold falls below a quarter of the first jump. We therefore choose **k = 4** with thresholds **[84, 130, 176, 222]**. The mean-coloured output cleanly separates the dark background, the mid-grey body, the bright midtone and the highlights; the random-RGB view shows that each colour corresponds to a contiguous region (good cohesiveness). Pushing to k = 5 or 6 mostly slices the bright region into thin sub-bands without revealing new structure.

![Best segmentation (k = 4)](figures/image1_best.png)

### 3.2 Image 2

![Input and histogram](figures/image2_input.png)

| k | thresholds | σ²B |
|---|------------|----:|
| 2 | [44, 146] | 2850.98 |
| 3 | [42, 108, 189] | 2968.74 |
| 4 | **[34, 73, 119, 196]** | **3027.41** |
| 5 | [26, 57, 81, 125, 200] | 3053.99 |
| 6 | [25, 53, 76, 107, 157, 215] | 3076.78 |

![σ²B vs k](figures/image2_score_vs_k.png)

![GWO convergence](figures/image2_convergence.png)

![All-k segmentation grid](figures/image2_k_sweep.png)

Image 2 has a flatter histogram than Image 1, but the elbow analysis still picks **k = 4** with thresholds **[34, 73, 119, 196]**. Visually this is the smallest *k* at which the main scene structures (background, mid-tones, foreground, highlights) all get their own segment without the brightest band being split into noise. The random-RGB rendering confirms that the four regions are spatially coherent. k = 5 and k = 6 give marginal numeric improvement (≈ 1 % each step) but introduce thin extra bands inside what is already a single object.

![Best segmentation (k = 4)](figures/image2_best.png)

### 3.3 Image 3

![Input and histogram](figures/image3_input.png)

| k | thresholds | σ²B |
|---|------------|----:|
| 2 | [54, 103] | 1038.09 |
| 3 | [45, 78, 122] | 1126.38 |
| 4 | [43, 70, 102, 150] | 1170.92 |
| 5 | **[40, 63, 86, 116, 165]** | **1196.18** |
| 6 | [38, 53, 71, 88, 115, 151] | 1206.58 |

![σ²B vs k](figures/image3_score_vs_k.png)

![GWO convergence](figures/image3_convergence.png)

![All-k segmentation grid](figures/image3_k_sweep.png)

Image 3 is the richest of the three; its histogram has the most distinct modes. The elbow heuristic chooses **k = 5** with thresholds **[40, 63, 86, 116, 165]**. At this setting the mean-coloured output preserves the perceptual structure of the scene (dark regions, several mid-tones and a bright cluster), and the random-RGB view shows that each colour maps onto a recognisable region. k = 6 yields a further σ²B improvement of just 0.9 %, and the additional split lands inside an already-cohesive band — a classic over-segmentation symptom.

![Best segmentation (k = 5)](figures/image3_best.png)

---

## 4. How we decide the optimal number of thresholds

Otsu's σ²B is **monotonically non-decreasing in *k*** — adding more thresholds can never reduce between-class separation. Therefore picking *k* by maximising σ²B alone always selects the largest *k* tried, which is not what we want. We combine two signals:

1. **Quantitative elbow.** Let `gain(k) = σ²B(k) − σ²B(k−1)`. The optimal *k* is the smallest one such that `gain(k) < 0.25 · gain(3)`, i.e. the marginal contribution has dropped to below a quarter of the first improvement (the helper `pick_optimal_k` in the notebook implements this). Below this point, σ²B is still climbing meaningfully; above it, the curve has flattened. The 0.25 threshold is a design choice — making it stricter (e.g. 0.15) pushes the chosen *k* up; relaxing it (e.g. 0.35) pushes it down.

2. **Qualitative cohesiveness.** A good *k* gives segments that look like *objects*, not *texture stripes*. The random-RGB output is the easiest way to spot over-segmentation: if a recognisable region of the image suddenly contains two random colours, the algorithm is splitting along a noise boundary and the previous *k* was probably better. If the colours track scene structures consistently, the chosen *k* is reasonable.

Across the three test images, the heuristic settles on **k = 4** for Image 1 and Image 2 and **k = 5** for Image 3, which agrees with the visual cohesiveness check. The σ²B-vs-k curves all show the same characteristic shape: a fast climb up to the chosen *k*, then a slow tail.

![σ²B vs k for all three images](figures/summary_score_vs_k.png)

The general advice is therefore: **do not optimise σ²B in isolation**. Combine the elbow rule with a visual sanity check using the random-RGB view, and prefer the smaller of the two candidate *k* values when the curve looks ambiguous, because over-segmentation is usually worse for downstream uses than under-segmentation.

---

## 5. Conclusion

The combination of GWO and Otsu's between-class variance gives a clean, fully unsupervised way of choosing both the number and the values of multi-thresholds for grayscale images. The key engineering details were:

* Keeping wolf positions in floating point and only quantising to integer thresholds when computing fitness.
* Pre-computing the histogram and global mean once per GWO call instead of on every fitness evaluation.
* Sorting and deduplicating thresholds before each fitness call to avoid the optimiser collapsing onto degenerate candidates.

The chosen settings (n_agents = 20, max_iter = 60) converge in well under a second per *k* on every test image, and the elbow heuristic produced visually sensible *k* values across three very different histograms.

---

## 6. Submission reminder

Before zipping:

1. Fill in `team.txt` with each member's full name and GUC ID.
2. Paste the shared notebook link into the **§ Top of this report** placeholder.
3. Re-zip if anything changed: `IP26_Assignment3.zip` is the required filename.
4. Submit via the Google Form: <https://forms.gle/y4Dg6Pt75bR5T4kFA>
