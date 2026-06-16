# Create a File Reader System: (5 Marks)
# • Ask user to enter a filename
# • Try to open and read the file
# • If file not found → print 'File does not exist!'
# • If file is empty → print 'File is empty!'
# • If success → print total number of lines in file
# • Add finally block → print 'Operation complete!'
try:
    filename = input("Enter filename: ")

    file = open(filename, "r")
    lines = file.read()
    file.close()

    if len(lines) == 0:
        print("File is empty!")
    else:
        print(len(lines))

except FileNotFoundError:
    print("File does not exist!")

finally:
    print("Operation complete!")
