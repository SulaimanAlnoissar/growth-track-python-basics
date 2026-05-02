from pathlib import Path


def read_students(file_path):
    students = []

    with open(file_path, "r") as file:
        for line in file:
            name, topic, score = line.strip().split(",")
            student = {
                "name": name,
                "topic": topic,
                "score": int(score)
            }
            students.append(student)

    return students


def calculate_average(students):
    total = 0

    for student in students:
        total += student["score"]

    return total / len(students)


def write_report(file_path, students, average):
    with open(file_path, "w") as file:
        file.write("Growth Track Python Basics Report\n")
        file.write("---------------------------------\n")

        for student in students:
            file.write(f'{student["name"]} studied {student["topic"]} and scored {student["score"]}\n')

        file.write(f"\nAverage score: {average:.2f}\n")


project_name = "Growth Track Python Basics"
project_folder = Path(__file__).parent

input_file = project_folder / "input.txt"
output_file = project_folder / "output.txt"

students_data = read_students(input_file)
average_score = calculate_average(students_data)
write_report(output_file, students_data, average_score)

print(f"{project_name} completed successfully.")
print(f"Report saved in {output_file}")