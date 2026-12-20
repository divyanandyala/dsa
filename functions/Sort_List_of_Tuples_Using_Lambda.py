students = [
    ("Divya", 85),
    ("Rahul", 70),
    ("Priya", 95),
    ("Kiran", 80)
]
# result=sorted(students,key=lambda x: x[1])
# print(result)


# descending order
result=sorted(students,key=lambda x: x[1], reverse=True)
print(result)
