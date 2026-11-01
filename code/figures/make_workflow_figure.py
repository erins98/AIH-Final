"""Workflow figure for the report/slides. Run: python make_workflow_figure.py <out_dir>"""
import sys, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

out = sys.argv[1] if len(sys.argv) > 1 else "."
C = dict(data="#DCE6F2", dataE="#5B7FA6", exp="#FBE5CC", expE="#C97B2A", ev="#DDEFD9", evE="#4E8F45")
fig, ax = plt.subplots(figsize=(7.2, 4.6)); ax.set_xlim(0, 100); ax.set_ylim(0, 64); ax.axis("off")

def box(x, y, w, h, title, body, fc, ec, tsize=8, bsize=6.6):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.25,rounding_size=1.2", fc=fc, ec=ec, lw=1.2))
    ax.text(x + w / 2, y + h - 2.0, title, ha="center", va="top", fontsize=tsize, fontweight="bold", color="#222")
    ax.text(x + w / 2, y + h - 6.2, body, ha="center", va="top", fontsize=bsize, color="#333", linespacing=1.35)

def arrow(p, q, color="#555"):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=9, lw=1.2, color=color))

# Row 1: data
W, H, G = 28.5, 17, 6
xs = [1, 1 + W + G, 1 + 2 * (W + G)]
y1 = 44
box(xs[0], y1, W, H, "1. Data sources",
    "MIMIC-CXR-JPG (images,\nCheXpert labels, view)\n+ MIMIC-IV (race, sex, age)\njoined on subject_id", C["data"], C["dataE"])
box(xs[1], y1, W, H, "2. Cohort build",
    "Frontal views (PA/AP) only\nRace: White / Black /\nHispanic / Asian\nOne image per patient\nn = 17,101", C["data"], C["dataE"])
box(xs[2], y1, W, H, "3. Preprocess + split",
    "256x256 grayscale\nPatient-level 70/15/15,\nstratified by race x sex\nLeakage check (0 overlap)\nSex-matched test subset", C["data"], C["dataE"])
arrow((xs[0] + W + 0.4, y1 + H / 2), (xs[1] - 0.4, y1 + H / 2))
arrow((xs[1] + W + 0.4, y1 + H / 2), (xs[2] - 0.4, y1 + H / 2))

# Row 2: experiments
y2 = 20
box(xs[0], y2, W, H + 2, "Exp 1: Baseline",
    "DenseNet-121 fine-tune\nEffusion, cardiomegaly,\npneumothorax\nAUROC by race and sex", C["exp"], C["expE"])
box(xs[1], y2, W, H + 2, "Exp 2: Probes",
    "Race/sex/age linear probes\non frozen embeddings\nFull cohort vs PA-only vs\nmetadata-only baseline\nSupport-device stratification", C["exp"], C["expE"], bsize=6.3)
box(xs[2], y2, W, H + 2, "Exp 3: Mitigation",
    "Adversarial debiasing\n(gradient reversal) and/or\ngroup-balanced resampling\nRe-run Exp 1 + Exp 2\nprobes after mitigation", C["exp"], C["expE"])
arrow((xs[0] + W + 0.4, y2 + (H + 2) / 2), (xs[1] - 0.4, y2 + (H + 2) / 2))
arrow((xs[1] + W + 0.4, y2 + (H + 2) / 2), (xs[2] - 0.4, y2 + (H + 2) / 2))
# split -> experiments
ax.plot([xs[2] + W / 2, xs[2] + W / 2], [y1 - 0.4, y1 - 3.2], color="#555", lw=1.2)
ax.plot([xs[2] + W / 2, xs[0] + W / 2], [y1 - 3.2, y1 - 3.2], color="#555", lw=1.2)
for x in xs:
    arrow((x + W / 2, y1 - 3.2), (x + W / 2, y2 + H + 2 + 0.4))

# Row 3: evaluation
y3 = 1.5
ax.add_patch(FancyBboxPatch((xs[0], y3), xs[2] + W - xs[0], 12, boxstyle="round,pad=0.25,rounding_size=1.2", fc=C["ev"], ec=C["evE"], lw=1.2))
ax.text(xs[0] + (xs[2] + W - xs[0]) / 2, y3 + 10.3, "4. Evaluation", ha="center", va="top", fontsize=8, fontweight="bold", color="#222")
ax.text(xs[0] + (xs[2] + W - xs[0]) / 2, y3 + 6.3, "Subgroup AUROC  |  TPR/FPR gaps (equalized odds)  |  Race-probe AUROC before/after mitigation\n"
        "Bootstrap 95% CIs  |  n per group reported  |  Grad-CAM for qualitative checks only", ha="center", va="top", fontsize=6.6, color="#333", linespacing=1.5)
for x in xs:
    arrow((x + W / 2, y2 - 0.4), (x + W / 2, y3 + 12.6), color="#555")

plt.savefig(f"{out}/workflow_v1.png", dpi=300, bbox_inches="tight", facecolor="white")
plt.savefig(f"{out}/workflow_v1.pdf", bbox_inches="tight")
print("saved")
