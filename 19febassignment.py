# Student Data Manager
# Assignment Date: 19/02/2026

# Function to assign grade based on marks
def assign_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 40:
        return "D"
    else:
        return "F"

# Storing student data in a dictionary
students = {
    "S1": {"name": "Anita", "marks": 85},
    "S2": {"name": "Rahul", "marks": 92},
    "S3": {"name": "Sneha", "marks": 76},
    "S4": {"name": "Vikram", "marks": 58},
    "S5": {"name": "Meera", "marks": 40}
}

# Calculate topper
topper = max(students.values(), key=lambda x: x["marks"])

# Calculate class average
total_marks = sum(student["marks"] for student in students.values())
class_average = total_marks / len(students)

# Assign grades to each student
for student in students.values():
    student["grade"] = assign_grade(student["marks"])

# Print results
print("---- Student Data ----")
for sid, info in students.items():
    print(f"{info['name']} scored {info['marks']} and received Grade {info['grade']}")

print("\nTopper:", topper["name"], "with", topper["marks"], "marks")
print("Class Average:", class_average)
