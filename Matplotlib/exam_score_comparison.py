"""
Project: Exam Score Improvement Comparison

Problem Statement:
Compare mock exam performance between Attempt 1 and Attempt 2 across four core
subjects (Physics, Chemistry, Mathematics, and Computer Science) using a
grouped bar chart with value labels above each bar, a title, legend, and gridlines.
"""

import os
import numpy as np
import matplotlib.pyplot as plt

os.makedirs("outputs", exist_ok=True)

subjects = ["Physics", "Chemistry", "Mathematics", "Computer Science"]
attempt_1 = [74, 79, 82, 89]
attempt_2 = [86, 88, 93, 97]

x = np.arange(len(subjects))
width = 0.35

plt.figure(figsize=(8.5, 4.8))
bars_1 = plt.bar(x - width / 2, attempt_1, width, label="Attempt 1", color="#94a3b8")
bars_2 = plt.bar(x + width / 2, attempt_2, width, label="Attempt 2", color="#2563eb")

for bar in bars_1:
    h = bar.get_height()
    plt.text(bar.get_x() + bar.get_width() / 2, h + 1.2, f"{h}%", ha="center", fontsize=9, fontweight="bold")

for bar in bars_2:
    h = bar.get_height()
    plt.text(bar.get_x() + bar.get_width() / 2, h + 1.2, f"{h}%", ha="center", fontsize=9, fontweight="bold", color="#1e3a8a")

plt.title("Exam Score Improvement Comparison", fontsize=13, fontweight="bold")
plt.xticks(x, subjects)
plt.ylabel("Score (%)")
plt.ylim(0, 110)
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.legend()

plt.savefig("outputs/exam_score_comparison.png", bbox_inches="tight", dpi=150)
plt.show()
