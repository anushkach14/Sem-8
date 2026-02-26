students= {
    "Ali": 82,
    "Sara": 67,
    "Ahmed": 91,
    "Zoya": 74,
    "John": 88
}


print("Students scoring above 75:")

for name, marks in students.items():
    if marks > 75:
        print(name, ":", marks)
