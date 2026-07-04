"""
STUDENT MANAGEMENT SYSTEM
A console app to add, view, search, update, and delete student records,
with data saved to a JSON file so records persist between runs.

Data structure:
Each student is a dictionary, stored in a list called `students`.
Example: {"id": 1, "name": "Asha", "age": 20, "course": "CSE"}
"""

import json
import os

DATA_FILE = "students.json"

students = []       # holds all student records
next_id = 1          # auto-incrementing ID for new students


# ---------- Persistence ----------

def load_students():
    """Load student records from the JSON file, if it exists."""
    global students, next_id

    if not os.path.exists(DATA_FILE):
        return  # no saved data yet, start fresh

    try:
        with open(DATA_FILE, "r") as f:
            students = json.load(f)
        if students:
            next_id = max(s["id"] for s in students) + 1
        print(f"Loaded {len(students)} student record(s) from {DATA_FILE}.")
    except (json.JSONDecodeError, IOError) as e:
        print(f"Warning: could not read {DATA_FILE} ({e}). Starting with an empty list.")
        students = []


def save_students():
    """Save the current student list to the JSON file."""
    try:
        with open(DATA_FILE, "w") as f:
            json.dump(students, f, indent=2)
    except IOError as e:
        print(f"Warning: could not save data ({e}). Your changes may be lost on exit.")


# ---------- Validation helpers ----------

def get_valid_name(prompt):
    """Keep asking until a non-empty name is entered."""
    while True:
        name = input(prompt).strip()
        if name:
            return name
        print("Name cannot be empty. Please try again.")


def get_valid_age(prompt):
    """Keep asking until a valid age (whole number, 1-120) is entered."""
    while True:
        raw = input(prompt).strip()
        try:
            age = int(raw)
            if 1 <= age <= 120:
                return age
            print("Age must be between 1 and 120.")
        except ValueError:
            print("Please enter a valid whole number for age.")


def get_valid_course(prompt):
    """Keep asking until a non-empty course is entered."""
    while True:
        course = input(prompt).strip()
        if course:
            return course
        print("Course cannot be empty. Please try again.")


def get_valid_id(prompt):
    """Keep asking until a valid whole-number ID is entered, or return None if blank."""
    raw = input(prompt).strip()
    if raw == "":
        return None
    try:
        return int(raw)
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return get_valid_id(prompt)


# ---------- Menu ----------

def print_header():
    print("=" * 35)
    print("  STUDENT MANAGEMENT SYSTEM")
    print("=" * 35)
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")


def add_student():
    global next_id
    print("\n--- Add Student ---")
    name = get_valid_name("Enter student name: ")
    age = get_valid_age("Enter student age: ")
    course = get_valid_course("Enter student course: ")

    student = {
        "id": next_id,
        "name": name,
        "age": age,
        "course": course
    }
    students.append(student)
    save_students()
    print(f"Student '{name}' added successfully with ID {next_id}.")
    next_id += 1


def view_students():
    print("\n--- All Students ---")
    if not students:
        print("No students found.")
        return

    print(f"{'ID':<5}{'Name':<20}{'Age':<6}{'Course':<15}")
    print("-" * 46)
    for s in students:
        print(f"{s['id']:<5}{s['name']:<20}{s['age']:<6}{s['course']:<15}")


def find_student_by_id(student_id):
    """Helper: returns the student dict matching an ID, or None."""
    for s in students:
        if s["id"] == student_id:
            return s
    return None


def search_student():
    print("\n--- Search Student ---")
    if not students:
        print("No students found.")
        return

    keyword = input("Enter student name or ID to search: ").strip()
    results = []

    for s in students:
        if keyword.lower() in s["name"].lower() or keyword == str(s["id"]):
            results.append(s)

    if not results:
        print("No matching student found.")
        return

    print(f"{'ID':<5}{'Name':<20}{'Age':<6}{'Course':<15}")
    print("-" * 46)
    for s in results:
        print(f"{s['id']:<5}{s['name']:<20}{s['age']:<6}{s['course']:<15}")


def update_student():
    print("\n--- Update Student ---")
    if not students:
        print("No students found.")
        return

    student_id = get_valid_id("Enter the ID of the student to update: ")
    if student_id is None:
        print("Update cancelled.")
        return

    student = find_student_by_id(student_id)
    if not student:
        print(f"No student found with ID {student_id}.")
        return

    print(f"Updating record for {student['name']} (leave blank to keep current value).")

    new_name = input(f"Name [{student['name']}]: ").strip()
    new_age_raw = input(f"Age [{student['age']}]: ").strip()
    new_course = input(f"Course [{student['course']}]: ").strip()

    if new_name:
        student["name"] = new_name

    if new_age_raw:
        try:
            new_age = int(new_age_raw)
            if 1 <= new_age <= 120:
                student["age"] = new_age
            else:
                print("Age must be between 1 and 120. Age not updated.")
        except ValueError:
            print("Invalid age entered. Age not updated.")

    if new_course:
        student["course"] = new_course

    save_students()
    print("Student record updated successfully.")


def delete_student():
    print("\n--- Delete Student ---")
    if not students:
        print("No students found.")
        return

    student_id = get_valid_id("Enter the ID of the student to delete: ")
    if student_id is None:
        print("Delete cancelled.")
        return

    student = find_student_by_id(student_id)
    if not student:
        print(f"No student found with ID {student_id}.")
        return

    confirm = input(f"Are you sure you want to delete {student['name']}? (y/n): ").strip().lower()
    if confirm == "y":
        students.remove(student)
        save_students()
        print("Student deleted successfully.")
    else:
        print("Delete cancelled.")


def main():
    load_students()

    while True:
        print_header()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("Thank you for using Student Management System!")
            break
        else:
            print("Invalid choice! Please enter a number from 1 to 6.")

        input("\nPress Enter to continue...")  # pause so output doesn't scroll away
        print()  # blank line before next menu


if __name__ == "__main__":
    main()