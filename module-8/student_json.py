
# Name: Robert Cuevas
# Date: November 24, 2026
# Assignment: Module 8 - JSON Practice
# Purpose: Read, display, update, and save student records.

import json
from pathlib import Path


# Function to display each student in the list
def print_students(class_list):
    for student in class_list:
        print(f"{student['L_Name']}, {student['F_Name']} : "
              f"ID = {student['Student_ID']} , "
              f"Email = {student['Email']}")


# Locate the JSON file in the program's directory
file_name = Path(__file__).with_name("Student.json")

# Load the original student list
with open(file_name, "r", encoding="utf-8") as file:
    class_list = json.load(file)

# Display the original student list
print("Original Student List:")
print_students(class_list)

# Add a new student to the list
class_list.append({
    "F_Name": "Robert",
    "L_Name": "Cuevas",
    "Student_ID": 78901,
    "Email": "student@example.com"
})

# Display the updated student list
print("\nUpdated Student List:")
print_students(class_list)

# Save the updated student list to the JSON file
with open(file_name, "w", encoding="utf-8") as file:
    json.dump(class_list, file, indent=4)

# Notify the user that the file was updated
print("\nThe Student.json file has been updated.")
