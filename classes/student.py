class student:
    def __init__(self, name, age, rollno, mark1, mark2):
        self.name = name
        self.age = age
        self.rollno = rollno
        self.mark1 = mark1
        self.mark2 = mark2

    def total_marks(self):
        return self.mark1 + self.mark2


student1 = student("rick", 16, 28, 99, 98)
student2 = student("nick", 15, 27, 98, 96)
