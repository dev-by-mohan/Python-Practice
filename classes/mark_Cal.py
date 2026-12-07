from student import student

student1 = student("rick", 16, 28, 99, 98)
student2 = student("nick", 15, 27, 98, 96)

print("Total marks of student1:", student1.total_marks())
print("Total marks of student2:", student2.total_marks())
total_marks = [student1.total_marks(), student2.total_marks()]
for i in total_marks:
    if i < 195 and i > 180:
        print("\nB grade")
        print(student1.name)
    else:
        print("\nA grade")
        print(student2.name)
