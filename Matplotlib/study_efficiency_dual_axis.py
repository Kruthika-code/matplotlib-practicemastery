Project Question:
You have tracked your monthly practice volume (number of coding problems solved) alongside your mock test accuracy (%) over 6 months (July to December).
Using Matplotlib, create a Dual-Axis Combo Chart (ax.twinx()): plot the problems solved as bars on the left Y-axis and the accuracy percentage 
as a line with markers on the right Y-axis. Add direct value labels, a combined legend, subtle gridlines, and save the final chart as m10.png.

import matplotlib.pyplot as plt
import numpy as np

# 1. Dataset: 6 months of problem-solving volume and mock test accuracy
months = ["Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
problems_solved = [45, 62, 78, 95, 110, 125]
accuracy_pct = [58, 63, 69, 74, 81, 86]

x = np.arange(len(months))

# 2. Create figure and primary axis (for Bars)
fig, ax1 = plt.subplots(figsize=(9, 6))

bar_color = "#4C72B0"
bars = ax1.bar(
    x,
    problems_solved,
    width=0.55,
    color=bar_color,
    alpha=0.80,
    label="Problems Solved",
)

ax1.set_xlabel("Month", fontsize=11)
ax1.set_ylabel("Problems Solved (Count)", fontsize=11, color=bar_color, fontweight="bold")
ax1.tick_params(axis="y", labelcolor=bar_color)
ax1.set_xticks(x)
ax1.set_xticklabels(months, fontsize=10)
ax1.set_ylim(0, 150)
ax1.yaxis.grid(True, linestyle="--", alpha=0.4)
ax1.set_axisbelow(True)

# Annotate bar values inside the top of each bar
for bar in bars:
    height = bar.get_height()
    ax1.text(
        bar.get_x() + bar.get_width() / 2,
        height - 9,
        f"{height}",
        ha="center",
        va="bottom",
        fontsize=9,
        fontweight="bold",
        color="white",
    )

# 3. Create secondary axis sharing the same X-axis (for Line)
ax2 = ax1.twinx()
line_color = "#E63946"
line = ax2.plot(
    x,
    accuracy_pct,
    color=line_color,
    linewidth=2.5,
    marker="o",
    markersize=7,
    label="Mock Accuracy (%)",
)

ax2.set_ylabel("Mock Test Accuracy (%)", fontsize=11, color=line_color, fontweight="bold")
ax2.tick_params(axis="y", labelcolor=line_color)
ax2.set_ylim(45, 100)

# Annotate line values above each marker
for xi, acc in zip(x, accuracy_pct):
    ax2.text(
        xi,
        acc + 2.2,
        f"{acc}%",
        ha="center",
        va="bottom",
        fontsize=9,
        fontweight="bold",
        color=line_color,
    )

# 4. Combine legends from both axes
handles1, labels1 = ax1.get_legend_handles_labels()
handles2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(
    handles1 + handles2,
    labels1 + labels2,
    loc="upper left",
    frameon=True,
    facecolor="white",
    edgecolor="#DDDDDD",
)

# 5. Title and clean borders
ax1.set_title(
    "Practice Volume vs. Mock Test Accuracy (6-Month Trend)",
    fontsize=14,
    fontweight="bold",
    pad=15,
)
ax1.spines["top"].set_visible(False)
ax2.spines["top"].set_visible(False)

plt.tight_layout()
plt.savefig("m10.png", dpi=150)
plt.show()
