# Create a Student Registration System: (5 Marks)
# • Create your own exception: InvalidAgeError
# • Create your own exception: InvalidMarksError
# • Ask user to enter: name, age, marks
# • If age < 15 or age > 30 → raise InvalidAgeError
# • If marks < 0 or marks > 100 → raise InvalidMarksError
# • If valid → print 'Student registered successfully!'

class InvalidAgeError(Exception):
    pass
class InvalidMarksError(Exception):
    pass

try:
    name = input("Enter the name")
    age = int(input("Enter age:"))
    marks = int(input("Enter marks"))

    if age < 15 or age >30:
        raise InvalidAgeError("Age must be in between 15 and 30")
    if marks < 0 or marks > 100:

        raise InvalidMarksError("Marks must be between 0 and 100")
    print("Student registration successfully!")

except InvalidMarksError as error:
    print(error)
except InvalidAgeError as error:
    print(error)
    