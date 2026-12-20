# Name: Priyanshu Mishra | ERP: 11048 | Unit: 5 | Question: 5.2
import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": [f"Student{i}" for i in range(1, 21)],
    "Python": [78,85,67,90,56,88,72,95,61,80,74,69,92,83,58,77,86,64,91,73],
    "Math":   [82,79,70,88,60,91,75,93,65,84,78,72,89,80,62,81,87,68,94,76],
    "AI":     [80,88,72,92,58,90,77,96,63,85,76,70,91,82,60,79,89,66,93,75],
    "DS":     [75,84,69,89,55,87,73,94,60,82,71,68,90,81,57,78,85,62,92,74],
    "DBMS":   [79,86,71,91,59,89,76,95,64,83,75,70,92,84,61,80,88,65,94,77]
}
df = pd.DataFrame(data)
subjects = ["Python", "Math", "AI", "DS", "DBMS"]
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100

def grade(p):
    if p >= 90: return "A"
    if p >= 80: return "B"
    if p >= 70: return "C"
    if p >= 60: return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(grade)
averages = df[subjects].mean()
print("Subject averages:\n", averages)
print("\nStudent results:\n", df[["Name","Total","Percentage","Grade"]])
grade_counts = df["Grade"].value_counts().reindex(["A","B","C","D","F"], fill_value=0)

plt.figure(figsize=(8,5))
bars = plt.bar(subjects, averages, label="Average marks")
plt.title("Average Marks per Subject")
plt.ylabel("Average Marks")
plt.grid(axis="y", alpha=0.3)
plt.legend()
for bar in bars:
    plt.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.5, f"{bar.get_height():.1f}", ha="center")
plt.tight_layout()
plt.savefig("subject_average.png", dpi=300)
plt.close()

plt.figure(figsize=(7,5))
plt.pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%",
        explode=[0.1,0,0,0,0], startangle=90)
plt.title("Grade Distribution")
plt.legend(grade_counts.index, title="Grades")
plt.tight_layout()
plt.savefig("grade_distribution.png", dpi=300)
plt.close()

plt.figure(figsize=(8,5))
plt.hist(df["Percentage"], bins=6, edgecolor="black", label="Students")
plt.title("Student Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y", alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)
plt.close()

df.to_csv("student_results.csv", index=False)
print("\nSaved 3 charts and student_results.csv")
