students = ["harry", "hermione", "ron"]

print(students[1])
print(students[0])
print(students[2])

# print list at a time
for student in students:
    print(student)

for s in students:
    print(s)

# if we also want to print position of student 
for i in range(len(students)):
    print(i + 1, students[i])


students = ["hermione", "harry", "ron", "draco"]
houses = ["gryffindor", "gryffindor", "gryffindor", "slytherin"]

students = {
    "hermione" : "gryffindor" , 
    "harry" : "gryffindor" ,
    "ron" : "gryffindor" ,
    "draco" : "slytherin"
}

# print out only values of specific keys not both
print(students["hermione"])
print(students["harry"])
print(students["ron"])
print(students["draco"])

# print out only keys not both
for student in students:
    print(student)

# print out both key and value
for student in students:
    print(student, students[student], sep=", ")

# more information 
students = [
    {"name": "hermione", "house": "gryffindor", "patronus": "otter"},
    {"name": "harry", "house": "gryffindor", "patronus": "stag"},
    {"name": "ron", "house": "gryffindor", "patronus": "jack russell terrier"},
    {"name": "draco", "house": "slytherin", "patronus": None},
]

for s in students:
    print(s["name"], s["house"], s["patronus"], sep=", ")

