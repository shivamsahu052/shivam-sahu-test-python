# . JSON — Student Database: (5 Marks)
# • Create a list of 4 students:
# Each student: name, age, city, course, marks
# • Save to 'students.json' with indent=4
# • Read the file back
# • Print only students with marks > 70
# • Print total number of students

import json


s = [
    {"name": "Rahul", "age": 20, "city": "Delhi", "course": "BCA", "marks": 80},
    {"name": "Amit", "age": 21, "city": "Mumbai", "course": "BBA", "marks": 65},
    {"name": "Priya", "age": 19, "city": "Pune", "course": "BCA", "marks": 75},
    {"name": "Neha", "age": 22, "city": "Indore", "course": "BCom", "marks": 60}
]

file = open("s.json", "w")
json.dump(s, indent=4)

file.close()

file = open("student.json", "r")
data = json.load(file)
file.close()

for stu in data:
    if stu["marks"]>70:
        print(s["name"])