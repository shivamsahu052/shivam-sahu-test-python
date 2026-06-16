# Set & Dictionary Operations: (6 Marks)
# • Create a set of 6 students (with 2 duplicates)
# • Print set — duplicates automatically removed
# • Add 2 new students to set
# • Create a dictionary of 4 students with their marks
# • Loop through dictionary:
# → marks >= 75: print 'Distinction'
# → marks >= 60: print 'Pass'
# → marks < 60 : print 'Fail'

students = {"rohan","sohan","prince","priyansh","shiv","monu"}
print("Students set :", students)

students.add("shivam")
students.add("ram")

print("After adding new students:",  students)

marks = {
    "shivam:", 85,
    "priyansh:", 90,
    "Nishant:", 85,
    "shivangi:", 75
}

for student, mark in marks.items() :
    if marks >= 75:
        print("distantion")
    elif marks >= 60:
        print("pass")
    else:
        print("fail")
    