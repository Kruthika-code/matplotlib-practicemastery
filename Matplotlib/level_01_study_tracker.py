"""
Level 1: Weekly Coding & Study Hours Tracker

Problem Statement:
Analyze weekly productivity across two core tracks: Coding Practice and Board Exam Study.
1. Plot both tracks over 7 days (Mon to Sun) on the same line chart using distinct
   markers ('o' for Coding, 's' for Exam Study) and line styles.
2. Add a horizontal dashed benchmark line at 4.0 hours representing the daily minimum target.
3. Include a chart title, axis labels, a legend, and subtle gridlines.
4. Save the output diagram cleanly to outputs/mpl_01.png.
"""

import os
import matplotlib.pyplot as plt

os.makedirs("outputs", exist_ok=True)

days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
coding_hours = [3.5, 4.5, 4.0, 5.0, 4.5, 6.0, 5.5]
study_hours = [4.0, 4.5, 3.5, 5.0, 4.5, 5.5, 4.0]

plt.figure(figsize=(8, 4.5))
plt.plot(days, coding_hours, marker="o", linewidth=2, color="#2563eb", label="Coding Practice")
plt.plot(days, study_hours, marker="s", linestyle="--", linewidth=2, color="#16a34a", label="Exam Study")
plt.axhline(4.0, color="#dc2626", linestyle=":", linewidth=1.5, label="Daily Target (4 hrs)")

plt.title("Level 1: Weekly Coding vs Exam Study Hours", fontsize=13, fontweight="bold")
plt.xlabel("Day of the Week")
plt.ylabel("Hours Spent")
plt.ylim(0, 7.5)
plt.grid(True, linestyle="--", alpha=0.4)
plt.legend()

plt.savefig("outputs/mpl_01.png", bbox_inches="tight", dpi=150)
plt.close()
