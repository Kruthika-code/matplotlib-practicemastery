"""
Project: Coding Platform Problem Breakdown

Problem Statement:
Analyze total coding problems solved across 5 platforms (LeetCode, Codewars,
SQLBolt, CodingBat, and HackerRank) using a horizontal bar chart with exact
value labels at the end of each bar, a title, axis labels, and vertical gridlines.
"""

import os
import matplotlib.pyplot as plt

os.makedirs("outputs", exist_ok=True)

platforms = ["HackerRank", "SQLBolt", "Codewars", "CodingBat", "LeetCode"]
solved = [65, 85, 110, 140, 210]
colors = ["#64748b", "#0ea5e9", "#f59e0b", "#10b981", "#2563eb"]

plt.figure(figsize=(8, 4.5))
bars = plt.barh(platforms, solved, color=colors, height=0.55)

for bar in bars:
    width = bar.get_width()
    plt.text(
        width + 4,
        bar.get_y() + bar.get_height() / 2,
        f"{width}",
        va="center",
        fontweight="bold",
        fontsize=10
    )

plt.title("Coding Platform Problem Breakdown", fontsize=13, fontweight="bold")
plt.xlabel("Problems Solved")
plt.xlim(0, 240)
plt.grid(axis="x", linestyle="--", alpha=0.4)

plt.savefig("outputs/coding_platform_breakdown.png", bbox_inches="tight", dpi=150)
plt.show()
