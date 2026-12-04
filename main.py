
# Import Pandas
import pandas as pd
import matplotlib.pyplot as plt
# Load student dataset
df = pd.read_csv("dataset/students.csv")

# Display complete dataset
print("\nSTUDENT DATASET")
print(df)

# Display first five rows
print("\nFIRST FIVE ROWS")
print(df.head())

# Display last five rows
print("\nLAST FIVE ROWS")
print(df.tail())

# Display dataset shape
print("\nDATASET SHAPE")
print(df.shape)

# Display dataset information
print("\nDATASET INFORMATION")
df.info()

# STEP 8: IDENTIFY MISSING VALUES

print("\nMISSING VALUES IN EACH COLUMN")

missing_values = df.isnull().sum()

print(missing_values)

# STEP 9: HANDLE MISSING VALUES

# Replace missing Age with average Age
df["Age"] = df["Age"].fillna(df["Age"].mean())

# Replace missing Marks with average Marks
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())

# Replace missing Attendance with average Attendance
df["Attendance"] = df["Attendance"].fillna(
    df["Attendance"].mean()
)

# Check missing values after cleaning
print("\nMISSING VALUES AFTER CLEANING")
print(df.isnull().sum())

# Display cleaned dataset
print("\nCLEANED DATASET")
print(df)

# STEP 10: CALCULATE AVERAGES AND MAXIMUM VALUES

# Calculate average marks
average_marks = df["Marks"].mean()

print("\nAVERAGE MARKS:", round(average_marks, 2))


# Calculate maximum marks
maximum_marks = df["Marks"].max()

print("MAXIMUM MARKS:", maximum_marks)


# Calculate minimum marks
minimum_marks = df["Marks"].min()

print("MINIMUM MARKS:", minimum_marks)


# Calculate average age
average_age = df["Age"].mean()

print("AVERAGE AGE:", round(average_age, 2))


# Calculate average attendance
average_attendance = df["Attendance"].mean()

print("AVERAGE ATTENDANCE:", round(average_attendance, 2))


# Find the student who scored maximum marks
topper = df.loc[df["Marks"].idxmax()]

print("\nTOPPER DETAILS")
print(topper)

# STEP 11: DEPARTMENT-WISE ANALYSIS

department_average = df.groupby("Department")["Marks"].mean()

print("\nDEPARTMENT-WISE AVERAGE MARKS")

print(department_average)


# Find highest-performing department
best_department = department_average.idxmax()

print("\nBEST PERFORMING DEPARTMENT:", best_department)


# Find maximum marks in each department
department_maximum = df.groupby("Department")["Marks"].max()

print("\nDEPARTMENT-WISE MAXIMUM MARKS")

print(department_maximum)

# STEP 12: STUDENT MARKS COMPARISON GRAPH

plt.figure(figsize=(10, 5))

plt.bar(df["Name"], df["Marks"])

plt.xlabel("Student Name")
plt.ylabel("Marks")

plt.title("Student Marks Comparison")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("output/marks_graph.png")

plt.show()

# STEP 13: DEPARTMENT-WISE AVERAGE GRAPH

plt.figure(figsize=(8, 5))

department_average.plot(kind="bar")

plt.xlabel("Department")
plt.ylabel("Average Marks")

plt.title("Department-wise Average Marks")

plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig("output/department_graph.png")

plt.show()

# STEP 14: MARKS DISTRIBUTION HISTOGRAM

plt.figure(figsize=(8, 5))

plt.hist(df["Marks"], bins=5, edgecolor="black")

plt.xlabel("Marks")
plt.ylabel("Number of Students")

plt.title("Student Marks Distribution")

plt.tight_layout()

plt.savefig("output/marks_distribution.png")

plt.show()
# STEP 15: SAVE CLEANED DATASET

df.to_csv("output/cleaned_students.csv", index=False)

print("\nCleaned dataset saved successfully!")

# STEP 16: GENERATE FINAL SUMMARY REPORT

# Calculate important statistics
total_students = len(df)

average_marks = df["Marks"].mean()

maximum_marks = df["Marks"].max()

minimum_marks = df["Marks"].min()

average_age = df["Age"].mean()

average_attendance = df["Attendance"].mean()

# Find topper
topper_name = df.loc[df["Marks"].idxmax(), "Name"]

# Find best department
department_avg = df.groupby("Department")["Marks"].mean()

best_department = department_avg.idxmax()

# Create summary
summary = f"""
====================================
     STUDENT DATA ANALYSIS REPORT
====================================

Total Students: {total_students}

Average Marks: {average_marks:.2f}

Maximum Marks: {maximum_marks}

Minimum Marks: {minimum_marks}

Average Age: {average_age:.2f}

Average Attendance: {average_attendance:.2f}%

Top Performing Student: {topper_name}

Best Performing Department: {best_department}

Total Missing Values Initially: {missing_values.sum()}

Missing values were handled using mean imputation.

====================================
          END OF REPORT
====================================
"""

# Display summary
print(summary)

# Save summary to text file
with open("output/summary.txt", "w") as file:
    file.write(summary)

print("Summary report saved successfully!")

