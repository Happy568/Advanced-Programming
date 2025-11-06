def load_students(filename):
    students = []
    with open(filename, 'r') as file:
        lines = file.readlines()
    for line in lines[1:]:
        data = line.strip().split(',')
        code = int(data[0])
        name = data[1]
        coursework = list(map(int, data[2:5]))
        exam = int(data[5])
        students.append({
            'code': code,
            'name': name,
            'coursework': coursework,
            'exam': exam
        })
    return students

def calculate_total(student):
    total_coursework = sum(student['coursework'])
    total = total_coursework + student['exam']
    percentage = (total / 160) * 100
    return total_coursework, total, percentage

def get_grade(percentage):
    if percentage >= 70:
        return 'A'
    elif percentage >= 60:
        return 'B'
    elif percentage >= 50:
        return 'C'
    elif percentage >= 40:
        return 'D'
    else:
        return 'F'

def view_all(students):
    total_percentage = 0
    for student in students:
        total_coursework, total, percentage = calculate_total(student)
        grade = get_grade(percentage)
        print(f"{student['name']} ({student['code']}) - Coursework: {total_coursework}, Exam: {student['exam']}, Total: {total}, Percentage: {percentage:.2f}%, Grade: {grade}")
        total_percentage += percentage
    print(f"Total students: {len(students)}")
    print(f"Average percentage: {total_percentage/len(students):.2f}%")

def view_individual(students):
    name = input("Enter student name: ")
    for student in students:
        if student['name'].lower() == name.lower():
            total_coursework, total, percentage = calculate_total(student)
            grade = get_grade(percentage)
            print(f"{student['name']} ({student['code']}) - Coursework: {total_coursework}, Exam: {student['exam']}, Total: {total}, Percentage: {percentage:.2f}%, Grade: {grade}")
            return
    print("Student not found.")

def show_highest(students):
    highest = None
    for student in students:
        _, _, percentage = calculate_total(student)
        if highest is None or percentage > calculate_total(highest)[2]:
            highest = student
    total_coursework, total, percentage = calculate_total(highest)
    grade = get_grade(percentage)
    print(f"{highest['name']} ({highest['code']}) - Coursework: {total_coursework}, Exam: {highest['exam']}, Total: {total}, Percentage: {percentage:.2f}%, Grade: {grade}")

def show_lowest(students):
    lowest = None
    for student in students:
        _, _, percentage = calculate_total(student)
        if lowest is None or percentage < calculate_total(lowest)[2]:
            lowest = student
    total_coursework, total, percentage = calculate_total(lowest)
    grade = get_grade(percentage)
    print(f"{lowest['name']} ({lowest['code']}) - Coursework: {total_coursework}, Exam: {lowest['exam']}, Total: {total}, Percentage: {percentage:.2f}%, Grade: {grade}")

def main():
    students = load_students('studentMarks.txt')
    while True:
        print("1. View all student records")
        print("2. View individual student record")
        print("3. Show student with highest total score")
        print("4. Show student with lowest total score")
        print("5. Exit")
        choice = int(input())
        if choice == 1:
            view_all(students)
        elif choice == 2:
            view_individual(students)
        elif choice == 3:
            show_highest(students)
        elif choice == 4:
            show_lowest(students)
        elif choice == 5:
            break

if __name__ == "__main__":
    main()
    