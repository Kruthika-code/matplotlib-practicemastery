"""
Project Overview:
Visualize a 4-week daily coding practice streak (hours logged per day) as an
annotated heatmap using Matplotlib's imshow(), highlighting peak focus days,
rest days, and overall weekly consistency.

Concepts Covered:
1. Build a 2D NumPy matrix representing 4 weeks x 7 days of coding hours.
2. Render a color-coded heatmap with ax.imshow() and a custom colormap (YlGn).
3. Add exact numeric labels inside every cell, dynamically switching text color
   (black/white) based on value for readability.
4. Configure custom weekday/week ticks, colorbar, title, and save as m7.png.
"""
import numpy as np
import matplotlib.pyplot as plt

days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
weeks = ["Week 1", "Week 2", "Week 3", "Week 4"]

hours = np.array([
    [2.5, 3.0, 1.5, 4.0, 3.5, 5.0, 2.0],
    [3.0, 4.5, 3.0, 2.5, 4.0, 6.0, 1.0],
    [1.0, 2.5, 4.0, 5.0, 3.0, 5.5, 3.5],
    [4.0, 4.5, 3.5, 5.5, 4.0, 6.5, 2.5]
])

fig, ax = plt.subplots(figsize=(9, 4.5))
im = ax.imshow(hours, cmap="YlGn", aspect="auto", vmin=0, vmax=7)

ax.set_xticks(np.arange(len(days)))
ax.set_yticks(np.arange(len(weeks)))
ax.set_xticklabels(days)
ax.set_yticklabels(weeks)

ax.set_title("4-Week Daily Coding Practice Heatmap (Hours)", fontsize=13, fontweight="bold", pad=12)
ax.set_xlabel("Day of Week", fontsize=10)
ax.set_ylabel("Week", fontsize=10)

for i in range(len(weeks)):
    for j in range(len(days)):
        val = hours[i, j]
        text_color = "white" if val >= 4.5 else "black"
        ax.text(j, i, f"{val:.1f}h", ha="center", va="center", color=text_color, fontsize=9, fontweight="bold")

cbar = fig.colorbar(im, ax=ax)
cbar.set_label("Hours Studied", fontsize=10)

plt.tight_layout()
plt.savefig("m7.png", dpi=150)
plt.show()
