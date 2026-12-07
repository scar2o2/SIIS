# SIIS IEEE Conference Paper: Compilation Package

This directory contains the self-contained publication package for the research paper:
**"Smart Infrastructure Intelligence System (SIIS): Multi-Model Detection, Spatial Clustering, and Priority Triage for Urban Roadways and Sanitation"**

---

## 1. Directory Contents

* **`paper.tex`**: Master LaTeX source file conforming to IEEE conference format.
* **`IEEEtran.cls`**: Official IEEEtran LaTeX document class file (v1.8b).
* **`fig1_arch.png`**: System architecture diagram (data ingestion and multi-model pipeline).
* **`fig2_detections.png`**: Multi-model visual inference examples across defect categories.
* **`fig3_curves.png`**: Validation performance trajectories during training.
* **`fig4_confusion.png`**: Confusion matrix for the municipal sanitation detection model.
* **`fig5_admin_map.png`**: Administrative GIS dashboard displaying clustered hazard markers.
* **`figures/`**: Mirrored figures directory for relative path compatibility.

---

## 2. Compilation Instructions

### Option A: Local Command Line (TeX Live / MiKTeX / MacTeX)
Run `pdflatex` twice from this directory to resolve section cross-references, equation labels, and citations:

```bash
pdflatex -interaction=nonstopmode paper.tex
pdflatex -interaction=nonstopmode paper.tex
```

### Option B: Overleaf (Cloud Compilation)
1. Zip the contents of this `paper/` directory:
   * `paper.tex`
   * `IEEEtran.cls`
   * All `.png` image files
2. Create a **New Project** $\to$ **Upload Project (ZIP)** on Overleaf.
3. Set the compiler to **pdfLaTeX** and set the main document to `paper.tex`.
4. Click **Recompile**.

---

## 3. Layout and Typographic Page-Budget Notes

The paper contains approximately 4,850 words of technical text, 5 figures, 3 tables, and 1 algorithm block. In the standard IEEEtran two-column format (9.5-inch text height, 3.5-inch column width, 10 pt font with 12 pt baseline skip), this content budget targets approximately **6 pages**.

### Explicit Layout Trade-Offs & Fine-Tuning:
If your target conference or camera-ready deadline requires strict page budgeting (e.g. exactly 6 pages without spilling onto page 7):
* **Figure Scaling**: Adjust the `width` parameter of the figures if needed:
  * `fig4_confusion.png`: Currently `width=0.88\columnwidth` (can be tuned to `0.80\columnwidth`).
  * `fig1_arch.png` / `fig5_admin_map.png`: Standard full column width (`\columnwidth`).
* **Table Padding**: Reduce vertical rule padding slightly by setting `\renewcommand{\arraystretch}{0.95}`.
* **Algorithm Font**: Algorithm 1 uses standard text sizing; if vertical space is tight, enclose inside `\small` before `\begin{algorithmic}[1]`.
* **Microtype**: `\usepackage{microtype}` is included in the preamble for automated margin kerning and font expansion, eliminating accidental widows and orphan lines without altering technical phrasing.
