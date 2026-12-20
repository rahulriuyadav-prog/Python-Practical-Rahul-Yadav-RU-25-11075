# Name: Rahul Yadav
# Roll Number: RU-25-11075
# Unit: 5
# Question: 5.2

"""Multi-Chart Student Performance Report"""
import matplotlib
matplotlib.use("Agg")  # save without opening a window
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

SUBJECTS = ["Maths", "Physics", "Chemistry", "English", "Computer"]


def grade(p):
    return "A" if p >= 80 else "B" if p >= 70 else "C" if p >= 60 else "D" if p >= 50 else "F"


def build_df(n=24):
    rng = np.random.default_rng(42)
    marks = np.clip(rng.normal(68, 15, (n, 5)).round(), 20, 100).astype(int)
    df = pd.DataFrame(marks, columns=SUBJECTS)
    df.insert(0, "Student", [f"S{i:02d}" for i in range(1, n + 1)])
    df["Total"] = df[SUBJECTS].sum(axis=1)
    df["Percentage"] = df["Total"] / (len(SUBJECTS) * 100) * 100
    df["Grade"] = df["Percentage"].apply(grade)
    return df


def main():
    df = build_df()
    avg = df[SUBJECTS].mean()
    print("Subject averages:\n", avg.round(2))
    print("\nGrade counts:\n", df["Grade"].value_counts())
    df.to_csv("student_data.csv", index=False)

    # (a) Bar chart
    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(SUBJECTS, avg.values, color=["#2b6cb0", "#c05621", "#2f855a", "#805ad5", "#b83280"],
                  label="Average marks")
    ax.bar_label(bars, fmt="%.1f", padding=3)
    ax.set(title="Average Marks per Subject", xlabel="Subject", ylabel="Average Marks", ylim=(0, 100))
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.legend()
    fig.savefig("bar_chart.png", dpi=300, bbox_inches="tight")
    plt.close(fig)

    # (b) Pie chart
    counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"]).dropna()
    explode = [0.12 if g == counts.idxmax() else 0 for g in counts.index]
    fig, ax = plt.subplots(figsize=(7, 7))
    wedges, *_ = ax.pie(counts, labels=counts.index, autopct="%1.1f%%", explode=explode,
                        startangle=90, shadow=True)
    ax.legend(wedges, [f"Grade {g}" for g in counts.index], title="Grades", loc="best")
    ax.set_title("Grade Distribution")
    fig.savefig("pie_chart.png", dpi=300, bbox_inches="tight")
    plt.close(fig)

    # (c) Histogram
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(df["Percentage"], bins=8, color="#2f855a", edgecolor="black", label="Students")
    ax.axvline(df["Percentage"].mean(), color="red", linestyle="--", label="Mean")
    ax.set(title="Distribution of Overall Percentages", xlabel="Percentage", ylabel="Number of Students")
    ax.grid(True, linestyle=":", alpha=0.6)
    ax.legend()
    fig.savefig("histogram.png", dpi=300, bbox_inches="tight")
    plt.close(fig)
    print("\nSaved: bar_chart.png, pie_chart.png, histogram.png")


if __name__ == "__main__":
    main()
