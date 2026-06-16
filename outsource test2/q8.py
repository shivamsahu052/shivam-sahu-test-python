#  File Handling — Employee System: (5 Marks)
# • Create 'employees.txt' and write 5 employees with salary
# • Read and print the file
# • Append 2 more employees
# • Read and print updated file
# • Check if file exists using os.path.exists()

f = open("empployee.txt" , "w")
f.write("PK-1000\n")
f.write("RL-1100\n")
f.write("XL-1200\n")
f.write("YX-1300\n")
f.write("SL-1400\n")

f.close()

f = open("empployee.txt" , "a")
f.write("fg-1800\n")
f.write("DN-4100")
f.close()
