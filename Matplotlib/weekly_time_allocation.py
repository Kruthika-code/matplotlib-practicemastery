"""
Project: Weekly Study Time Allocation

Problem Statement:
Visualize daily study hours broken down into Python & DSA, Board Exam Prep,
and Mock Tests across 7 days using a stacked bar chart with total hours
labeled above each bar and an 8.0-hour daily target reference line.
"""

import os
import numpy as np
import matplotlib.pyplot as plt

os.makedirs("outputs", exist_ok=True)

days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
python_dsa = np.array([3.0, 3.5, 2.5, 4.0, 3.5, 4.5, 4.0])
board_prep = np.array([3.5, 3.5, 4.0, 3.0, 3.5, 3.0, 2.5])
mock_tests = np.array([1.0, 1.5, 1.0, 1.5, 1.0, 2.0, 1.5])
totals = python_dsa + board_prep + mock_tests

plt.figure(figsize=(8.5, 4.8))
plt.bar(days, python_dsa, width=0.55, label="Python & DSA", color="#2563eb")
plt.bar(days, board_prep, width=0.55, bottom=python_dsa, label="Board Exam Prep", color="#10b981")
plt.bar(days, mock_tests, width=0.55, bottom=python_dsa + board_prep, label="Mock Tests", color="#f59e0b")

plt.axhline(8.0, color="#dc2626", linestyle="--", linewidth=1.5, label="Daily Target (8.0 hrs)")

for i, total in enumerate(totals):
    plt.text(i, total + 0.2, f"{total:.1f}h", ha="center", fontsize=9.5, fontweight="bold")

plt.title("Weekly Study Time Allocation", fontsize=13, fontweight="bold")
plt.ylabel("Total Hours")
plt.ylim(0, 11.0)
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.legend(loc="upper left", ncol=2)

plt.savefig("outputs/weekly_time_allocation.png", bbox_inches="tight", dpi=150)
plt.show()
