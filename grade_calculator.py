# Week 2 - Student Grade Calculator
# Author: Shrey Aman

def calculate_grade(avg):
    if avg >= 90:
        return "A", "Excellent performance"
    elif avg >= 80:
        return "B", "Very good work"
    elif avg >= 70:
        return "C", "Good, can improve"
    elif avg >= 60:
        return "D", "Needs improvement"
    else:
        return "F", "Failed, study harder"

def get_valid_marks(subject):
    while True:
        try:
            marks = float(input(f"Enter marks for {subject} (0-100): "))
            if 0 <= marks <= 100:
                return marks
            else:
                print("Marks must be between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")

def main():
    print("="*50)
    print("        STUDENT GRADE CALCULATOR")
    print("="*50)

    while True:
        try:
            n = int(input("Enter number of students: "))
            if n > 0:
                break
            else:
                print("Enter a positive number.")
        except ValueError:
            print("Invalid input.")

    students = []

    for i in range(n):
        print(f"\nStudent {i+1}")
        name = input("Name: ").strip()
        while name == "":
            name = input("Name cannot be empty. Enter again: ")

        m1 = get_valid_marks("Math")
        m2 = get_valid_marks("Science")
        m3 = get_valid_marks("English")

        avg = (m1 + m2 + m3) / 3
        grade, comment = calculate_grade(avg)

        students.append((name, avg, grade, comment))

    print("\n" + "="*60)
    print(f"{'Name':<15}{'Average':<10}{'Grade':<8}Comment")
    print("-"*60)
    for s in students:
        print(f"{s[0]:<15}{s[1]:<10.2f}{s[2]:<8}{s[3]}")

    avgs = [s[1] for s in students]
    print("-"*60)
    print(f"Class Average: {sum(avgs)/len(avgs):.2f}")
    print(f"Highest Average: {max(avgs):.2f}")
    print(f"Lowest Average: {min(avgs):.2f}")
    print("="*60)

if __name__ == "__main__":
    main()
