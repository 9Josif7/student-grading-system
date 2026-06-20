

students = [
    {
        "name": "Marko",
        "courses": {
            "Python": 9,
            "Math": 8,
            "Algorithms": 10
        }
    },
    {
        "name": "Ana",
        "courses": {
            "Python": 6,
            "Math": 7,
            "Algorithms": 5
        }
    },
    {
        "name": "Petar",
        "courses": {
            "Python": 10,
            "Math": 9,
            "Algorithms": 9
        }
    },
    {
        "name": "Stefan",
        "courses": {
            "Python": 5,
            "Math": 5,
            "Algorithms": 5
        }
    },
    {
        "name": "Milofinka",
        "courses": {
            "Python": 10,
            "Math": 10,
            "Algorithms": 10
        }
    },

]
max_student = ""
min_student = ""
max_avg = float("-inf")
min_avg = float("inf")
stud_list = []
new_course = input("Enter a new course: ")
new_grade = int(input("Enter a new grade: "))
passed = 0
total_students = len(students)


for student in students:

    total = 0
    count = 0
    name = student["name"]
    courses = student["courses"]
    student["courses"][new_course] = new_grade
    for grades in courses.values():
        total += grades
        count += 1
    average = total / count
    stud_list.append((name,average))


    if average >= 6:
        passed += 1
        print(f"{name} - average: {average} - passed!")
    else:
        print(f"{name} - average: {average} - failed!")


    if average > max_avg:
        max_avg = average
        max_student = name
    if average < min_avg:
        min_avg = average
        min_student = name

stud_list.sort(key=lambda x: x[1], reverse=True)

precent = (passed / total_students) * 100
print(f"Passed precentage: {precent}%")

print(stud_list)



print(f"Best student is {max_student} with an average of: {max_avg}")
print(f"Worst student is {min_student} with an average of: {min_avg}")






