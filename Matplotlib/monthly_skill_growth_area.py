Project Question:
Using Matplotlib, create a Stacked Area Chart to visualize both how each individual skill area grew and 
how your total weekly study volume scaled over the 12-week period. Add a legend, subtle gridlines, a callout marking the week you hit peak total hours,

import matplotlib.pyplot as plt
import numpy as np

# 1. Dataset: Weekly study hours across 12 weeks
weeks = np.arange(1, 13)
week_labels = [f"W{w}" for w in weeks]

python_dsa = np.array([10, 12, 11, 14, 15, 13, 14, 15, 16, 15, 14, 16])
sql_db = np.array([2, 3, 4, 4, 5, 6, 5, 5, 4, 5, 4, 4])
math_stats = np.array([3, 3, 4, 5, 5, 6, 7, 6, 7, 6, 7, 6])
ai_ml_projects = np.array([1, 2, 3, 4, 6, 7, 8, 10, 12, 14, 15, 16])

# Calculate total weekly hours to find the peak week
total_hours = python_dsa + sql_db + math_stats + ai_ml_projects
peak_idx = np.argmax(total_hours)
peak_week = weeks[peak_idx]
peak_value = total_hours[peak_idx]

# 2. Create figure and axis
fig, ax = plt.subplots(figsize=(10, 6))

# 3. Draw stacked area chart
labels = ["Python & DSA", "SQL & Databases", "Math & Stats", "AI / ML Projects"]
colors = ["#4C72B0", "#55A868", "#DD8452", "#8172B3"]

ax.stackplot(
    weeks,
    python_dsa,
    sql_db,
    math_stats,
    ai_ml_projects,
    labels=labels,
    colors=colors,
    alpha=0.82,
    edgecolor="white",
    linewidth=0.8,
)

# 4. Highlight and annotate the peak week
ax.scatter([peak_week], [peak_value], color="#111111", zorder=5, s=50)
ax.annotate(
    f"Peak: {peak_value} hrs (W{peak_week})",
    xy=(peak_week, peak_value),
    xytext=(peak_week - 2.8, peak_value + 3),
    fontsize=9.5,
    fontweight="bold",
    color="#111111",
    arrowprops=dict(arrowstyle="->", color="#111111", lw=1.2),
)

# 5. Formatting, labels, legend, and grid
ax.set_title(
    "12-Week Skill Growth & Total Study Volume",
    fontsize=14,
    fontweight="bold",
    pad=15,
)
ax.set_xlabel("Week", fontsize=11)
ax.set_ylabel("Hours Studied per Week", fontsize=11)
ax.set_xticks(weeks)
ax.set_xticklabels(week_labels)
ax.set_xlim(1, 12)
ax.set_ylim(0, peak_value + 8)

ax.yaxis.grid(True, linestyle="--", alpha=0.45)
ax.set_axisbelow(True)

# Place legend above the chart in a single horizontal row
ax.legend(loc="upper left", ncol=2, frameon=True, facecolor="white", edgecolor="#DDDDDD")

# Clean up top and right borders
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

plt.tight_layout()
plt.savefig("m8.png", dpi=150)
plt.show()
