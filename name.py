name = "John doe"
print("original name:" , name)

name_upper = name.upper()
print("Uppercase name:", name_upper)

name_counter = len(name.replace(" ", ""))
print("Number of character:", name_counter)

splitted_name = name.split(" ")
print("First name:", splitted_name[0])
print("Last name:", splitted_name[1])

First_name = splitted_name[0][0]
Last_name = splitted_name[1][0]

print(f"Initials: {First_name.upper()}.{Last_name.upper()}")
