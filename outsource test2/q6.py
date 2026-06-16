# 6. List & Tuple Operations: (4 Marks)
# • Create a list of 8 city names
# • Print first 4 cities
# • Print last 4 cities
# • Add a new city at end
# • Remove the first city
# • Convert list to tuple and print

Names = ["panna","bhopal","indore","Itarsi","jabalpur","pune","balgalore","bombay"]


    

print("first four cities:", Names[:4])
print("last four cities:", Names[-4:])

Names.append("delhi")
print("new city added")

Names.pop(0)
print("remove city")
cities_tuple = tuple(Names)
print("tuple")