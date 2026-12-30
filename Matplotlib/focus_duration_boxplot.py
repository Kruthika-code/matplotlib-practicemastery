Project Question:
You have tracked your uninterrupted deep-focus session durations (in minutes) across four core study activities—Python/DSA, SQL Practice, ML Theory, 
and Project Building—over the past month.

import matplotlib.pyplot as plt
import numpy as np

# 1. Sample dataset: focus session durations (in minutes) per activity
np.random.seed(42)
python_dsa = np.random.normal(loc=55, scale=12, size=25).clip(20, 95)
sql_practice = np.random.normal(loc=40, scale=8, size=25).clip(15, 70)
ml_theory = np.random.normal(loc=48, scale=15, size=25).clip(20, 90)
project_building = np.append(
    np.random.normal(loc=75, scale=14, size=23).clip(35, 110),
    [135, 140],  # Intentional high outliers (hackathon/flow-state days)
)

data = [python_dsa, sql_practice, ml_theory, project_building]
labels = ["Python / DSA", "SQL Practice", "ML Theory", "Project Building"]
colors = ["#4C72B0", "#55A868", "#C44E52", "#8172B3"]

# 2. Create figure and axis
fig, ax = plt.subplots(figsize=(9, 6))

# 3. Draw styled box plot
bp = ax.boxplot(
    data,
    tick_labels=labels,
    patch_artist=True,
    medianprops=dict(color="#111111", linewidth=2),
    whiskerprops=dict(color="#555555", linewidth=1.3),
    capprops=dict(color="#555555", linewidth=1.3),
    flierprops=dict(
        marker="o",
        markerfacecolor="#E63946",
        markeredgecolor="#E63946",
        markersize=6,
        alpha=0.8,
    ),
)

# Apply colors to each box
for patch, color in zip(bp["boxes"], colors):
    patch.set_facecolor(color)
    patch.set_alpha(0.75)

# 4. Annotate median values above each median line
for i, category_data in enumerate(data, start=1):
    median_val = np.median(category_data)
    ax.text(
        i,
        median_val + 3,
        f"{median_val:.0f}m",
        ha="center",
        va="bottom",
        fontsize=9,
        fontweight="bold",
        color="#111111",
    )

# 5. Formatting, labels, and grid
ax.set_title(
    "Deep-Focus Session Duration by Study Category",
    fontsize=14,
    fontweight="bold",
    pad=15,
)
ax.set_ylabel("Session Duration (minutes)", fontsize=11)
ax.set_xlabel("Study Category", fontsize=11)
ax.yaxis.grid(True, linestyle="--", alpha=0.5)
ax.set_axisbelow(True)

# Clean up top and right borders
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

plt.tight_layout()
plt.savefig("m7.png", dpi=150)
plt.show()
