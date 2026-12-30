#Nested Dictionary
student = {
    "name" : "rahul kumar",
    "subjects" : {
        "phy" : 97,
        "chem" : 98,
        "math" : 95
    }
}

new_dict = {"name" : "Tanishq","city" : "Delhi", "age": 16}
student.update(new_dict)
print(student)

# print("BEFORE")
# print(student["name2"]) #error
# print("AFTER")