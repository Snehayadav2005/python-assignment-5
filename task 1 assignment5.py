def main():
    # Step 1: Create the dictionary with student names and their marks
    student_marks = {
        "Alice": 85,
        "Bob": 78,
        "Charlie": 92,
        "Diana": 88,
        "Ethan": 76
    }

    # Step 2: Ask the user to input a student's name
    name = input("Enter the student's name: ")

    # Step 3 & 4: Retrieve and display the marks or show a 'not found' message
    if name in student_marks:
        print(f"{name}'s marks: {student_marks[name]}")
    else:
        print(f"Student '{name}' not found in the records.")

# Run the program
if __name__ == "__main__":
    main()
