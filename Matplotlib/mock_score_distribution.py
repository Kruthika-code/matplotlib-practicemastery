"""
Project: Mock Test Score Distribution

Problem Statement:
Analyze the score distribution across 40 practice mock exams using a 10-point
binned histogram with frequency counts above each bar, vertical reference lines
for Mean and Median scores, a title, axis labels, and subtle gridlines.
"""

import os
import numpy as np
import matplotlib.pyplot as plt

os.makedirs("outputs", exist_ok=True)

scores = np.array([
    48, 52, 55, 58, 61, 63, 64, 65, 67, 68,
    70, 71, 72, 73, 74, 74, 75, 76, 77, 78,
    79, 80, 81, 82, 82, 83, 84, 85, 86, 87,
    88, 89, 90, 91, 92, 93, 94, 95, 96, 98
])

bins = [40, 50, 60, 70, 80, 90, 100]
mean_score = np.mean(scores)
median_score = np.median(scores)

plt.figure(figsize=(8.5, 4.8))
counts, edges, patches = plt.hist(
    scores,
    bins=bins,
    color="#3b82f6",
    edgecolor="#1e3a8a",
    linewidth=1.2,
    alpha=0.85
)

for count, left, right in zip(counts, edges[:-1], edges[1:]):
    if count > 0:
        plt.text(
            (left + right) / 2,
            count + 0.3,
            f"{int(count)}",
            ha="center",
            fontsize=9.5,
            fontweight="bold"
        )

plt.axvline(mean_score, color="#dc2626", linestyle="--", linewidth=1.8, label=f"Mean ({mean_score:.1f})")
plt.axvline(median_score, color="#16a34a", linestyle=":", linewidth=2.0, label=f"Median ({median_score:.1f})")

plt.title("Mock Test Score Distribution", fontsize=13, fontweight="bold")
plt.xlabel("Score Bracket")
plt.ylabel("Number of Tests")
plt.xticks(bins)
plt.ylim(0, max(counts) + 2.5)
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.legend(loc="upper left")

plt.savefig("outputs/mock_score_distribution.png", bbox_inches="tight", dpi=150)
plt.show()
