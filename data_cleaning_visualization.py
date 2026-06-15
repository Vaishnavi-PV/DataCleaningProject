import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("student_data.csv")

print("Original Dataset")
print(df.head())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Remove duplicates
df = df.drop_duplicates()

# Save cleaned data
df.to_csv("cleaned_student_data.csv", index=False)

# Average Scores
avg_math = df["Math_Score"].mean()
avg_science = df["Science_Score"].mean()
avg_english = df["English_Score"].mean()

print("\nAverage Scores")
print("Math:", avg_math)
print("Science:", avg_science)
print("English:", avg_english)

# --------------------------
# Visualization 1
# --------------------------
subjects = ["Math", "Science", "English"]
averages = [avg_math, avg_science, avg_english]

plt.figure(figsize=(6,4))
plt.bar(subjects, averages)
plt.title("Average Subject Scores")
plt.ylabel("Score")
plt.savefig("average_scores.png")
plt.show()

# --------------------------
# Visualization 2
# --------------------------
plt.figure(figsize=(6,4))
plt.hist(df["Attendance"], bins=5)
plt.title("Attendance Distribution")
plt.xlabel("Attendance")
plt.ylabel("Students")
plt.savefig("attendance_distribution.png")
plt.show()

# --------------------------
# Visualization 3
# --------------------------
gender_avg = df.groupby("Gender")["Math_Score"].mean()

plt.figure(figsize=(5,5))
plt.pie(gender_avg,
        labels=gender_avg.index,
        autopct="%1.1f%%")
plt.title("Math Score Distribution by Gender")
plt.savefig("gender_math_piechart.png")
plt.show()

print("\nProject Completed Successfully!")