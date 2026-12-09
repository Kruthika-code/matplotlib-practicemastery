"""
Project: Study Hours vs. Mock Score Correlation

Problem Statement:
Analyze the relationship between weekly study hours and mock exam percentage
scores across 16 mock tests using a scatter plot with a fitted linear trendline
and an annotation callout for the peak mock exam score.
"""

import os
import numpy as np
import matplotlib.pyplot as plt

os.makedirs("outputs", exist_ok=True)

study_hours = np.array([18, 20, 22, 24, 25, 27, 28, 30, 31, 33, 35, 36, 38, 40, 42, 44])
mock_scores = np.array([58, 62, 60, 66, 68, 71, 70, 75, 78, 79, 83, 82, 87, 90, 92, 95])

slope, intercept = np.polyfit(study_hours, mock_scores, 1)
trendline = slope * study_hours + intercept

plt.figure(figsize=(8.5, 4.8))
plt.scatter(study_hours, mock_scores, color="#2563eb", s=65, alpha=0.85, edgecolors="#1e3a8a", label="Mock Test Attempt")
plt.plot(study_hours, trendline, color="#dc2626", linestyle="--", linewidth=2, label=f"Trendline (y = {slope:.2f}x + {intercept:.1f})")

peak_idx = np.argmax(mock_scores)
plt.annotate(
    f"Peak: {mock_scores[peak_idx]}% ({study_hours[peak_idx]} hrs)",
    xy=(study_hours[peak_idx], mock_scores[peak_idx]),
    xytext=(study_hours[peak_idx] - 9, mock_scores[peak_idx] - 3),
    arrowprops=dict(arrowstyle="->", color="#0f172a", lw=1.2),
    fontsize=9.5,
    fontweight="bold"
)

plt.title("Study Hours vs. Mock Score Correlation", fontsize=13, fontweight="bold")
plt.xlabel("Weekly Study Hours")
plt.ylabel("Mock Exam Score (%)")
plt.xlim(15, 47)
plt.ylim(50, 102)
plt.grid(True, linestyle="--", alpha=0.4)
plt.legend(loc="upper left")

plt.savefig("outputs/study_score_correlation.png", bbox_inches="tight", dpi=150)
plt.show()
