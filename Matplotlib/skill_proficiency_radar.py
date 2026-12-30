Project Question:
create a Radar (Spider) Chart using polar coordinates to overlay both timelines with translucent filled areas.
Add clear category labels, radial gridlines, a legend, and save the final chart as m9.png.

import matplotlib.pyplot as plt
import numpy as np

# 1. Dataset: Self-assessment scores (0-10) across 6 core skills
categories = [
    "Python",
    "DSA",
    "SQL",
    "Data Viz",
    "Math & Stats",
    "ML Concepts",
]
day_1 = [4.0, 2.5, 3.0, 2.0, 5.0, 1.5]
day_90 = [8.5, 6.5, 7.5, 8.0, 7.0, 6.0]

# Compute angles for each axis and close the loop for the polygon
num_vars = len(categories)
angles = np.linspace(0, 2 * np.pi, num_vars, endpoint=False).tolist()
angles += angles[:1]

day_1_closed = day_1 + day_1[:1]
day_90_closed = day_90 + day_90[:1]

# 2. Create figure with polar projection
fig, ax = plt.subplots(figsize=(7, 7), subplot_kw=dict(polar=True))

# Start first axis at the top (12 o'clock) and go clockwise
ax.set_theta_offset(np.pi / 2)
ax.set_theta_direction(-1)

# 3. Plot Day 1 baseline and Day 90 progress
ax.plot(
    angles, day_1_closed, color="#8D99AE", linewidth=2, linestyle="--", label="Day 1 (Baseline)"
)
ax.fill(angles, day_1_closed, color="#8D99AE", alpha=0.20)

ax.plot(
    angles, day_90_closed, color="#4C72B0", linewidth=2.5, marker="o", markersize=6, label="Day 90 (Current)"
)
ax.fill(angles, day_90_closed, color="#4C72B0", alpha=0.25)

# 4. Configure category labels and radial ticks
ax.set_xticks(angles[:-1])
ax.set_xticklabels(categories, fontsize=11, fontweight="bold")
ax.set_ylim(0, 10)
ax.set_yticks([2, 4, 6, 8, 10])
ax.set_yticklabels(["2", "4", "6", "8", "10"], color="#666666", fontsize=9)
ax.set_rlabel_position(30)

# Subtle grid styling
ax.grid(color="#CCCCCC", linestyle="--", linewidth=0.8)
ax.spines["polar"].set_color("#AAAAAA")

# 5. Title and legend
ax.set_title(
    "Skill Proficiency Radar: Day 1 vs. Day 90",
    fontsize=14,
    fontweight="bold",
    pad=24,
)
ax.legend(loc="upper right", bbox_to_anchor=(1.22, 1.12), frameon=True, facecolor="white", edgecolor="#DDDDDD")

plt.tight_layout()
plt.savefig("m9.png", dpi=150)
plt.show()
