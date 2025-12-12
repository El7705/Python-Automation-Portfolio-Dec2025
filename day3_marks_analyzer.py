import pandas as pd
df=pd.read_csv('student_marks.csv')
print("\n---Initial Data Head ---")
print(df.head())
print("\n--- Data Info ---")
print(df.info())
print("\n--- Data Description ---")
print(df.describe())

# Calculate average marks
average_marks = df['Marks'].mean()
print(f"\nAverage Marks: {average_marks}")
# Find highest and lowest marks
highest_marks = df['Marks'].max()
lowest_marks = df['Marks'].min()
print(f"\nHighest Mark: {highest_marks}")
print(f"\nLowest Mark: {lowest_marks}")



# --- Pandas Data Cleaning (Fixing the Messy Data) ---

# 1. Handling Missing Data (Original Day 17 Task)
# Notice Attendance for ID 104 is missing, and Marks for ID 107 is 'NaN'
df_cleaned = df.dropna(subset=['Marks', 'Attendance']) 
print("\n--- After Dropping Missing Rows ---")
print(df_cleaned)

# 2. Handling Invalid Data (Original Day 17 Task)
# Marks cannot be over 100 (ID 105 has 102)
# Keep only rows where Marks <= 100
df_valid_marks = df_cleaned[df_cleaned['Marks'] <= 100]
print("\n--- After Filtering Invalid Marks (>100) ---")
print(df_valid_marks)

# 3. Sorting Data (Original Day 17 Task)
# Sort the students by their Marks in descending order (highest first)
df_sorted = df_valid_marks.sort_values(by='Marks', ascending=False)
print("\n--- Students Sorted by Marks ---")
print(df_sorted)