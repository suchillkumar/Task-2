
# ==============================================================
# WEEK 1 PROJECT: STUDENT PERFORMANCE DATA ANALYSIS
# Python | NumPy | Pandas | Matplotlib
# ==============================================================

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# --------------------------------------------------------------
# 1. PROJECT SETUP
# --------------------------------------------------------------

print("\n" + "=" * 65)
print("          STUDENT PERFORMANCE DATA ANALYSIS")
print("=" * 65)

output_folder = "Student_Analysis_Output"
os.makedirs(output_folder, exist_ok=True)

# --------------------------------------------------------------
# 2. CREATE STUDENT DATASET
# --------------------------------------------------------------

data = {
    "Student_ID": range(101, 121),

    "Name": [
        "Arun", "Bala", "Charan", "David", "Elan",
        "Frank", "Gokul", "Hari", "John", "Kumar",
        "Manoj", "Naveen", "Praveen", "Rahul",
        "Sanjay", "Surya", "Vijay", "Ajay",
        "Karthik", "Ravi"
    ],

    "Maths": [
        90, 75, 60, 95, 45, 80, 70, 88, 55, 92,
        78, 85, np.nan, 67, 89, 72, 94, 58, 81, 76
    ],

    "Science": [
        85, 80, 65, 92, 50, 85, 75, 90, 60, 89,
        82, 88, 79, np.nan, 91, 74, 96, 55, 84, 78
    ],

    "English": [
        88, 72, 70, 90, 55, 82, 72, 85, 58, 95,
        80, 86, 75, 68, 90, 78, np.nan, 60, 83, 80
    ],

    "Computer": [
        95, 78, 68, 98, 48, 88, 80, 92, 62, 94,
        85, 90, 82, 70, 95, 76, 98, 65, 87, 83
    ]
}

df = pd.DataFrame(data)

# Save original dataset
df.to_csv("students.csv", index=False)

# --------------------------------------------------------------
# 3. DISPLAY ORIGINAL DATA
# --------------------------------------------------------------

print("\n1. ORIGINAL STUDENT DATA")
print("-" * 65)

print(df.to_string(index=False))

print("\nTotal Students:", len(df))

# --------------------------------------------------------------
# 4. DATASET INFORMATION
# --------------------------------------------------------------

print("\n2. DATASET INFORMATION")
print("-" * 65)

print("Rows and Columns:", df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nData Types:")
print(df.dtypes)

# --------------------------------------------------------------
# 5. MISSING VALUE ANALYSIS
# --------------------------------------------------------------

print("\n3. MISSING VALUE ANALYSIS")
print("-" * 65)

missing = df.isnull().sum()

print(missing)

print("\nTotal Missing Values:", missing.sum())

# --------------------------------------------------------------
# 6. DATA CLEANING
# --------------------------------------------------------------

print("\n4. DATA CLEANING")
print("-" * 65)

subjects = ["Maths", "Science", "English", "Computer"]

for subject in subjects:
    df[subject] = df[subject].fillna(df[subject].median())

print("Missing values replaced using subject-wise median.")

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# --------------------------------------------------------------
# 7. NUMPY CALCULATIONS
# --------------------------------------------------------------

print("\n5. NUMPY ANALYSIS")
print("-" * 65)

marks = df[subjects].to_numpy()

print("Average Marks:", round(np.mean(marks), 2))
print("Highest Marks:", np.max(marks))
print("Lowest Marks:", np.min(marks))
print("Standard Deviation:", round(np.std(marks), 2))

# --------------------------------------------------------------
# 8. TOTAL, AVERAGE AND PERCENTAGE
# --------------------------------------------------------------

df["Total"] = df[subjects].sum(axis=1)

df["Average"] = df[subjects].mean(axis=1)

df["Percentage"] = (df["Total"] / 400) * 100

# --------------------------------------------------------------
# 9. GRADE CALCULATION
# --------------------------------------------------------------

def calculate_grade(percentage):

    if percentage >= 90:
        return "A"

    elif percentage >= 80:
        return "B"

    elif percentage >= 70:
        return "C"

    elif percentage >= 60:
        return "D"

    else:
        return "F"


df["Grade"] = df["Percentage"].apply(calculate_grade)

# --------------------------------------------------------------
# 10. PASS AND FAIL CALCULATION
# --------------------------------------------------------------

def calculate_result(row):

    for subject in subjects:

        if row[subject] < 35:
            return "Fail"

    return "Pass"


df["Result"] = df.apply(calculate_result, axis=1)

# --------------------------------------------------------------
# 11. DISPLAY FINAL PERFORMANCE
# --------------------------------------------------------------

print("\n6. FINAL STUDENT PERFORMANCE")
print("-" * 65)

columns = [
    "Student_ID", "Name", "Maths", "Science",
    "English", "Computer", "Total",
    "Average", "Percentage", "Grade", "Result"
]

print(df[columns].round(2).to_string(index=False))

# --------------------------------------------------------------
# 12. SUBJECT-WISE ANALYSIS
# --------------------------------------------------------------

print("\n7. SUBJECT-WISE AVERAGE")
print("-" * 65)

subject_average = df[subjects].mean()

print(subject_average.round(2))

best_subject = subject_average.idxmax()

weakest_subject = subject_average.idxmin()

print("\nBest Subject:", best_subject)

print("Subject Needing Improvement:", weakest_subject)

# --------------------------------------------------------------
# 13. TOP AND LOWEST PERFORMERS
# --------------------------------------------------------------

print("\n8. STUDENT PERFORMANCE RANKING")
print("-" * 65)

top_student = df.loc[df["Percentage"].idxmax()]

lowest_student = df.loc[df["Percentage"].idxmin()]

print("\nTop Performing Student:")
print("Name:", top_student["Name"])
print("Percentage:", round(top_student["Percentage"], 2))
print("Grade:", top_student["Grade"])

print("\nLowest Performing Student:")
print("Name:", lowest_student["Name"])
print("Percentage:", round(lowest_student["Percentage"], 2))
print("Grade:", lowest_student["Grade"])

# --------------------------------------------------------------
# 14. GRADE DISTRIBUTION
# --------------------------------------------------------------

print("\n9. GRADE DISTRIBUTION")
print("-" * 65)

grade_distribution = df["Grade"].value_counts().reindex(
    ["A", "B", "C", "D", "F"], fill_value=0
)

print(grade_distribution)

# --------------------------------------------------------------
# 15. PASS AND FAIL ANALYSIS
# --------------------------------------------------------------

print("\n10. PASS AND FAIL ANALYSIS")
print("-" * 65)

pass_count = (df["Result"] == "Pass").sum()

fail_count = (df["Result"] == "Fail").sum()

total_students = len(df)

pass_percentage = pass_count / total_students * 100

fail_percentage = fail_count / total_students * 100

print("Total Students:", total_students)
print("Passed Students:", pass_count)
print("Failed Students:", fail_count)

print("Pass Percentage:", round(pass_percentage, 2), "%")
print("Fail Percentage:", round(fail_percentage, 2), "%")

# --------------------------------------------------------------
# 16. STUDENTS NEEDING IMPROVEMENT
# --------------------------------------------------------------

print("\n11. STUDENTS NEEDING IMPROVEMENT")
print("-" * 65)

improvement = df[df["Percentage"] < 60]

if not improvement.empty:

    print(
        improvement[
            ["Student_ID", "Name", "Percentage", "Grade"]
        ].round(2).to_string(index=False)
    )

else:

    print("No students need improvement.")

# --------------------------------------------------------------
# 17. OVERALL PERFORMANCE INSIGHTS
# --------------------------------------------------------------

print("\n12. OVERALL PERFORMANCE INSIGHTS")
print("-" * 65)

overall_average = df["Percentage"].mean()

print("Class Average:", round(overall_average, 2), "%")

print("Best Subject:", best_subject)

print("Weakest Subject:", weakest_subject)

print("Highest Percentage:", round(df["Percentage"].max(), 2))

print("Lowest Percentage:", round(df["Percentage"].min(), 2))

# --------------------------------------------------------------
# 18. CHART 1: SUBJECT-WISE PERFORMANCE
# --------------------------------------------------------------

plt.figure(figsize=(9, 6))

plt.bar(subjects, subject_average.values, edgecolor="black")

plt.title("Subject-Wise Average Performance")

plt.xlabel("Subjects")

plt.ylabel("Average Marks")

plt.ylim(0, 100)

plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

plt.savefig(
    os.path.join(output_folder, "subject_performance.png")
)

# --------------------------------------------------------------
# 19. CHART 2: GRADE DISTRIBUTION
# --------------------------------------------------------------

plt.figure(figsize=(8, 6))

plt.pie(
    grade_distribution.values,
    labels=grade_distribution.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Student Grade Distribution")

plt.tight_layout()

plt.savefig(
    os.path.join(output_folder, "grade_distribution.png")
)

# --------------------------------------------------------------
# 20. CHART 3: MARKS DISTRIBUTION
# --------------------------------------------------------------

plt.figure(figsize=(9, 6))

plt.hist(
    df["Percentage"],
    bins=8,
    edgecolor="black"
)

plt.title("Student Percentage Distribution")

plt.xlabel("Percentage")

plt.ylabel("Number of Students")

plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

plt.savefig(
    os.path.join(output_folder, "marks_distribution.png")
)

# --------------------------------------------------------------
# 21. CHART 4: INDIVIDUAL STUDENT PERFORMANCE
# --------------------------------------------------------------

plt.figure(figsize=(12, 6))

plt.bar(
    df["Name"],
    df["Percentage"],
    edgecolor="black"
)

plt.title("Individual Student Performance")

plt.xlabel("Students")

plt.ylabel("Percentage")

plt.xticks(rotation=45)

plt.ylim(0, 100)

plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

plt.savefig(
    os.path.join(output_folder, "individual_performance.png")
)

# --------------------------------------------------------------
# 22. EXPORT CLEANED DATASET
# --------------------------------------------------------------

cleaned_file = os.path.join(
    output_folder, "cleaned_students.csv"
)

df.to_csv(cleaned_file, index=False)

# --------------------------------------------------------------
# 23. EXPORT SUMMARY REPORT
# --------------------------------------------------------------

summary = pd.DataFrame({
    "Metric": [
        "Total Students",
        "Class Average",
        "Passed Students",
        "Failed Students",
        "Pass Percentage",
        "Fail Percentage",
        "Best Subject",
        "Weakest Subject",
        "Top Student",
        "Lowest Student"
    ],

    "Value": [
        total_students,
        round(overall_average, 2),
        pass_count,
        fail_count,
        round(pass_percentage, 2),
        round(fail_percentage, 2),
        best_subject,
        weakest_subject,
        top_student["Name"],
        lowest_student["Name"]
    ]
})

summary.to_csv(
    os.path.join(output_folder, "summary_report.csv"),
    index=False
)

# --------------------------------------------------------------
# 24. FINAL PROJECT REPORT
# --------------------------------------------------------------

print("\n" + "=" * 65)

print("              FINAL PROJECT REPORT")

print("=" * 65)

print("\nDataset Created Successfully")

print("Original Dataset: students.csv")

print("Cleaned Dataset:", cleaned_file)

print("Summary Report: output/summary_report.csv")

print("\nGenerated Charts:")

print("1. Subject Performance Chart")

print("2. Grade Distribution Chart")

print("3. Marks Distribution Histogram")

print("4. Individual Student Performance Chart")

print("\nAll analysis and exports completed successfully!")

print("=" * 65)

# --------------------------------------------------------------
# 25. DISPLAY ALL CHARTS
# --------------------------------------------------------------

plt.show()
