# Program to accept student details and assign grade

# Input student details
name = input("Enter student name: ")
department = input("Enter department: ")
semester = input("Enter semester: ")

# Input marks
m1 = float(input("Enter marks in Subject 1: "))
m2 = float(input("Enter marks in Subject 2: "))
m3 = float(input("Enter marks in Subject 3: "))

# Calculate average
average = (m1 + m2 + m3) / 3

# Assign grade
if average >= 90 and average <= 100:
    grade = "S"
elif average >= 80:
    grade = "A"
elif average >= 65:
    grade = "B"
elif average >= 50:
    grade = "C"
elif average >= 40:
    grade = "D"
else:
    grade = "F"

# Display result
print("\n--- Student Result ---")
print("Name:", name)
print("Department:", department)
print("Semester:", semester)
print("Average Marks:", round(average, 2))
print("Grade:", grade)
