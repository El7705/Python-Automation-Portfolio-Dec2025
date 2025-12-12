marks = [88, 75, 92, 55, 61, 99]
highest = max(marks)
marks.remove(min(marks)) # Removes 55
print(f"Highest Mark: {highest}, Remaining List: {marks}")

marks.sort() # Sorts the list ascending
top_three = marks[-3:] # Slices the last 3
print(f"Top 3 Marks: {top_three}")

student_record = {
 "Roll": "ECE01",
 "Name": "Ravi",
 "Marks": top_three,
 "Branch": "Electronics"
}
student_record["Branch"] = "ECE - Automation"
print(f"Ravi's Branch: {student_record['Branch']}")

if 99 in student_record['Marks']: print("Ravi is a Topper!")